"""Capture file upload and preview commands with no provider traffic."""

import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

import test_example_requests as requests


class FileUploadExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(prefix="curl file examples ")
        cls.addClassCleanup(cls.temp.cleanup)
        cls.stubs = Path(cls.temp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture
    capture_payload = requests.ExampleRequests.capture_payload
    query = requests.ExampleRequests.query

    def check_request(self, name, method, endpoint, method_flag):
        platform, suffix = ("Windows", ".bat") if requests.WINDOWS else ("Linux", ".sh")
        argv, = self.capture(f"{platform}/File uploading/{name}{suffix}")
        url, = [arg for arg in argv if arg.startswith("https://")]
        self.assertEqual(urlsplit(url).netloc, "api.route4me.com")
        self.assertEqual(urlsplit(url).path, "/actions/upload/" + endpoint)
        self.assertEqual(argv[argv.index(method_flag) + 1], method)
        return argv

    def test_bulk_addresses_file(self):
        with patch.dict(os.environ, ROUTE4ME_API_KEY="offline-key"):
            argv = self.check_request("upload_geocoding_addresses", "POST", "json-geocode.php", "--request")
        self.assertEqual(self.query(argv), {"api_key": ["offline-key"]})
        self.assertIn("Content-Type: application/json", argv)
        file_arg = argv[argv.index("--data-binary") + 1]
        self.assertTrue(file_arg.startswith("@"))
        payload = Path(file_arg[1:])
        self.assertTrue(payload.is_absolute())
        self.assertEqual(json.loads(payload.read_text(encoding="utf-8"))["rows"][0]["ZIP"], 43215)

    def test_geocoding_preserves_single_and_bulk_payload_bytes(self):
        platform, suffix = ("Windows", ".bat") if requests.WINDOWS else ("Linux", ".sh")
        script = f"{platform}/File uploading/upload_geocoding_addresses{suffix}"
        first = {"ADDRESS": "100 Example Street", "CITY": "Columbus", "STATE": "OH", "ZIP": 43215}
        second = {**first, "ADDRESS": "200 Example Street", "ALIAS": "Café & warehouse"}
        with tempfile.TemporaryDirectory() as folder, patch.dict(os.environ, ROUTE4ME_API_KEY="offline-key"):
            payload = Path(folder) / "geocoding rows.json"
            for rows in ([first], [first, second, first]):
                with self.subTest(row_count=len(rows)):
                    original = json.dumps({"rows": rows}, ensure_ascii=False, indent=2).encode("utf-8")
                    payload.write_bytes(original)
                    exit_code, calls, recorded = self.capture_payload(script, str(payload))
                    self.assertEqual(exit_code, 0)
                    argv, = calls
                    self.assertEqual(argv, [
                        "--fail", "--silent", "--show-error", "--request", "POST",
                        "--header", "Accept: application/json", "--header", "Content-Type: application/json",
                        "--data-binary", "@" + str(payload),
                        "https://api.route4me.com/actions/upload/json-geocode.php?api_key=offline-key",
                    ])
                    self.assertEqual(recorded, original)

    def test_geocoding_file_and_upload_id(self):
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / "example addresses.csv"
            file.write_text("address\n100 Example Street\n", encoding="utf-8")
            with patch.dict(os.environ, ROUTE4ME_API_KEY="offline-key", ROUTE4ME_UPLOAD_ID="offline-id",
                            ROUTE4ME_UPLOAD_FILE=str(file)):
                argv = self.check_request("upload_file_for_geocoding", "POST", "csv-xls-geocode.php", "--request")
            self.assertEqual(argv[argv.index("--form") + 1], "strFilename=@" + str(file))
        self.assertEqual(self.query(argv), {"api_key": ["offline-key"], "strUploadID": ["offline-id"]})

    def test_existing_preview_is_get(self):
        argv = self.check_request("preview_file", "GET", "csv-xls-preview.php", "-X")
        self.assertEqual(self.query(argv)["format"], ["json"])
        self.assertTrue(self.query(argv)["strUploadID"][0])


if __name__ == "__main__":
    unittest.main()
