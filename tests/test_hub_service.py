import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from opensmartphone.hub_service import HubService
from opensmartphone.hub_server import serve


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

    def test_duplicate_download_is_blocked_without_network(self):
        with tempfile.TemporaryDirectory() as tmp:
            service = HubService(Path(tmp))
            with patch("opensmartphone.hub_service.threading.Thread.start"):
                first = service.start_download("libqmi")
                self.assertEqual(first["status"], "queued")
                with self.assertRaises(FileExistsError):
                    service.start_download("libqmi")

    def test_server_refuses_non_loopback_bind(self):
        with self.assertRaises(ValueError):
            serve(host="0.0.0.0", port=8765)


if __name__ == "__main__":
    unittest.main()
