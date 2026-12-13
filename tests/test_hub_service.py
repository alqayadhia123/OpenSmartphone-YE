import json
import io
import subprocess
import tempfile
import unittest
from pathlib import Path
from threading import Thread
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from http.server import ThreadingHTTPServer
from unittest.mock import patch

from opensmartphone.hub_service import HubService
from opensmartphone.hub_server import UI_FILE, make_handler, serve
from opensmartphone.cli import main


class HubServiceTests(unittest.TestCase):
    def test_search_filters_by_query_and_category(self):
        with tempfile.TemporaryDirectory() as tmp:
            service = HubService(Path(tmp))
            rows = service.search("protocol", "cellular")
            self.assertTrue(rows)
            self.assertTrue(all(row["category"] == "cellular" for row in rows))

    def test_unknown_category_has_no_results(self):
        with tempfile.TemporaryDirectory() as tmp:
            service = HubService(Path(tmp))
            self.assertEqual(service.search("", "not-a-category"), [])

    def test_download_path_rejects_traversal_and_unknown_ids(self):
        with tempfile.TemporaryDirectory() as tmp:
            service = HubService(Path(tmp))
            with self.assertRaises(ValueError):
                service._destination("../outside")
            with self.assertRaises(ValueError):
                service._destination("not-in-catalog")

    def test_download_path_refuses_symlinks(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "downloads"
            root.mkdir()
            outside = Path(tmp) / "outside"
            outside.mkdir()
            (root / "libqmi").symlink_to(outside, target_is_directory=True)
            service = HubService(root)
            with self.assertRaises(ValueError):
                service._destination("libqmi")

    def test_downloads_only_show_valid_provenance_manifests(self):
        with tempfile.TemporaryDirectory() as tmp:
            service = HubService(Path(tmp))
            project = Path(tmp) / "libqmi"
            project.mkdir()
            (project / "OPENSOURCE_HUB_PROVENANCE.json").write_text(
                json.dumps({"resource_id": "libqmi", "commit": "a" * 40}),
                encoding="utf-8",
            )
            self.assertEqual([x["id"] for x in service.downloads()], ["libqmi"])

    def test_delete_requires_matching_provenance(self):
        with tempfile.TemporaryDirectory() as tmp:
            service = HubService(Path(tmp))
            project = Path(tmp) / "libqmi"
            project.mkdir()
            (project / "OPENSOURCE_HUB_PROVENANCE.json").write_text(
                json.dumps({"resource_id": "different-project"}), encoding="utf-8"
            )
            with self.assertRaises(ValueError):
                service.delete_download("libqmi")
            self.assertTrue(project.exists())

    def test_download_worker_records_commit_and_provenance(self):
        with tempfile.TemporaryDirectory() as tmp:
            service = HubService(Path(tmp))
            commit = "b" * 40

            class FakeProcess:
                def __init__(self, destination):
                    self.stderr = io.StringIO("Receiving objects: 100% (10/10), done.\\n")
                    self.destination = Path(destination)
                def wait(self, timeout=None):
                    return 0
                def poll(self):
                    return None
                def terminate(self):
                    return None
                def kill(self):
                    return None

            def fake_popen(command, **kwargs):
                Path(command[-1]).mkdir(parents=True)
                return FakeProcess(command[-1])

            completed = subprocess.CompletedProcess(["git"], 0, commit + "\\n", "")
            with patch("opensmartphone.hub_service.subprocess.Popen", side_effect=fake_popen):
                with patch("opensmartphone.hub_service.subprocess.run", return_value=completed):
                    job = service.start_download("libqmi")
                    service._jobs[job["id"]]["thread"].join(timeout=5)
            final = service.job_status(job["id"])
            self.assertEqual(final["status"], "complete")
            self.assertEqual(final["commit"], commit)
            self.assertEqual([item["id"] for item in service.downloads()], ["libqmi"])

    def test_failed_download_cleans_partial_clone(self):
        with tempfile.TemporaryDirectory() as tmp:
            service = HubService(Path(tmp))

            class FakeProcess:
                def __init__(self):
                    self.stderr = io.StringIO("fatal: simulated clone failure\\n")
                def wait(self, timeout=None):
                    return 1
                def poll(self):
                    return None
                def terminate(self):
                    return None
                def kill(self):
                    return None

            def fake_popen(command, **kwargs):
                Path(command[-1]).mkdir(parents=True)
                return FakeProcess()

            with patch("opensmartphone.hub_service.subprocess.Popen", side_effect=fake_popen):
                job = service.start_download("libqmi")
                service._jobs[job["id"]]["thread"].join(timeout=5)
            self.assertEqual(service.job_status(job["id"])["status"], "failed")
            self.assertFalse((Path(tmp) / "libqmi").exists())

    def test_duplicate_download_is_blocked_without_network(self):
        with tempfile.TemporaryDirectory() as tmp:
            service = HubService(Path(tmp))
            with patch("opensmartphone.hub_service.threading.Thread.start"):
                first = service.start_download("libqmi")
                self.assertEqual(first["status"], "queued")
                with self.assertRaises(FileExistsError):
                    service.start_download("libqmi")

    def test_server_serves_ui_and_rejects_foreign_host(self):
        with tempfile.TemporaryDirectory() as tmp:
            service = HubService(Path(tmp))
            server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(service))
            thread = Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                base = "http://127.0.0.1:" + str(server.server_port)
                with urlopen(base + "/", timeout=3) as response:
                    self.assertEqual(response.status, 200)
                    self.assertIn("مركز المصادر المفتوحة", response.read().decode("utf-8"))
                request = Request(base + "/api/resources", headers={"Host":"attacker.example"})
                with self.assertRaises(HTTPError) as caught:
                    urlopen(request, timeout=3)
                self.assertEqual(caught.exception.code, 403)
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=3)

    def test_cli_hub_ui_help_is_available(self):
        with self.assertRaises(SystemExit) as caught:
            main(["hub-ui", "--help"])
        self.assertEqual(caught.exception.code, 0)

    def test_packaged_ui_assets_are_present(self):
        self.assertTrue(UI_FILE.is_file())
        self.assertTrue(UI_FILE.with_name("app.css").is_file())
        self.assertTrue(UI_FILE.with_name("app.js").is_file())
        prototype = Path(__file__).resolve().parents[1] / "prototype" / "ui"
        for asset in ("index.html", "app.css", "app.js"):
            self.assertEqual((UI_FILE.parent / asset).read_bytes(), (prototype / asset).read_bytes())

    def test_server_refuses_non_loopback_bind(self):
        with self.assertRaises(ValueError):
            serve(host="0.0.0.0", port=8765)


if __name__ == "__main__":
    unittest.main()
