"""Capture file upload and preview commands with no provider traffic."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

import test_example_requests as requests
from test_multipart_boundary import capture_server, offline_curl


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
        curl = shutil.which("curl.exe") or shutil.which("curl")
        self.assertIsNotNone(curl, "curl is required for the geocoding upload regression")
        platform, suffix = ("Windows", ".bat") if requests.WINDOWS else ("Linux", ".sh")
        script = f"{platform}/File uploading/upload_geocoding_addresses{suffix}"
        path = "/actions/upload/json-geocode.php?api_key=offline-key"
        first = {"ADDRESS": "100 Example Street", "CITY": "Columbus", "STATE": "OH", "ZIP": 43215}
        second = {**first, "ADDRESS": "200 Example Street", "ALIAS": "Café & warehouse"}
        bulk = [first, second, first]
        response = '{\r\n  "label": "Café 東京"\r\n}\r\n'.encode("utf-8")
        with tempfile.TemporaryDirectory() as folder, patch.dict(os.environ, ROUTE4ME_API_KEY="offline-key"):
            payload = Path(folder) / "geocoding rows.json"
            for rows, newline in (([first], b"\n"), (bulk, b"\n"), (bulk, b"\r\n")):
                with self.subTest(row_count=len(rows), newline=newline):
                    original = json.dumps({"rows": rows}, ensure_ascii=False, indent=2).encode("utf-8")
                    original = original.replace(b"\n", newline)
                    payload.write_bytes(original)
                    exit_code, calls, recorded = self.capture_payload(script, str(payload))
                    self.assertEqual(exit_code, 0)
                    argv, = calls
                    # Replay only the expected options and replace the provider URL with loopback.
                    self.assertEqual(argv, [
                        "--fail", "--silent", "--show-error", "--request", "POST",
                        "--header", "Accept: application/json", "--header", "Content-Type: application/json",
                        "--data-binary", "@" + str(payload), "https://api.route4me.com" + path,
                    ])
                    self.assertEqual(recorded, original)
                    with capture_server(response) as (server, captured):
                        local_url = f"http://127.0.0.1:{server.server_port}{path}"
                        result = subprocess.run(
                            offline_curl(curl) + argv[:-1] + [local_url],
                            cwd=folder, check=True, timeout=10, stdin=subprocess.DEVNULL,
                            capture_output=True,
                        )
                        actual_path, content_types, body = captured.get(timeout=2)
                        self.assertEqual(actual_path, path)
                        self.assertEqual(content_types, ["application/json"])
                        self.assertEqual(body, original)
                        self.assertTrue(captured.empty(), "one request per upload")
                    self.assertEqual(result.stdout, response)
                    self.assertEqual(result.stderr, b"")
                    self.assertEqual(payload.read_bytes(), original)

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
