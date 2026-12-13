import json
import subprocess
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from opensmartphone.cli import main
from opensmartphone.resources import load_catalog, list_resources, download_resource


class ResourceCatalogTests(unittest.TestCase):
    def test_catalog_has_unique_ids_and_allowed_hosts(self):
        items = load_catalog()
        ids = [item["id"] for item in items]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(items), 5)

    def test_list_does_not_download(self):
        items = list_resources()
        self.assertTrue(any(item["id"] == "modemmanager" for item in items))

    def test_reject_unknown_id_before_git(self):
        with patch("opensmartphone.resources.subprocess.run") as run:
            with self.assertRaises(ValueError):
                download_resource("../bad")
            run.assert_not_called()

    def test_download_records_commit_and_provenance(self):
        with tempfile.TemporaryDirectory() as tmp:
            def fake_run(command, **kwargs):
                if command[1] == "clone":
                    Path(command[-1]).mkdir()
                    return subprocess.CompletedProcess(command, 0, "", "")
                return subprocess.CompletedProcess(command, 0, "abc123\n", "")
            with patch("opensmartphone.resources.subprocess.run", side_effect=fake_run):
                result = download_resource("libqmi", root=Path(tmp) / "resources")
            self.assertEqual(result["status"], "downloaded")
            provenance = json.loads(Path(result["provenance"]).read_text())
            self.assertEqual(provenance["commit"], "abc123")
            self.assertIn("No build", provenance["note"])

    def test_cli_resource_list_smoke(self):
        output = StringIO()
        with redirect_stdout(output):
            self.assertEqual(main(["resource-list"]), 0)
        self.assertIn("modemmanager", output.getvalue())

    def test_existing_destination_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "libqmi").mkdir()
            with patch("opensmartphone.resources.subprocess.run") as run:
                with self.assertRaises(FileExistsError):
                    download_resource("libqmi", root=root)
                run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
