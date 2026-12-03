"""Offline captures for the singular address-book create request."""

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


class SingleAddressCreation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="single-address-")
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture
    query = requests.ExampleRequests.query

    def example(self, *arguments):
        platform = "Windows" if requests.WINDOWS else "Linux"
        suffix = ".bat" if requests.WINDOWS else ".sh"
        args, = self.capture(f"API_5/{platform}/AddressBook/create_address{suffix}", *arguments)
        return args

    def assert_request(self, args):
        url, = [arg for arg in args if arg.startswith("https://")]
        self.assertEqual(urlsplit(url).netloc, "wh.route4me.com")
        self.assertEqual(urlsplit(url).path, "/modules/api/v5.0/address-book/addresses")
        self.assertEqual(self.query(args), {"api_key": ["offline-key"]})
        self.assertEqual(args[args.index("--request") + 1], "POST")
        self.assertEqual(args[args.index("-o") + 1], "create_address_RESPONSE.json")
        self.assertIn("Content-Type: application/json", args)
        self.assertIn("Accept: application/json", args)
        data = args[args.index("--data-binary") + 1]
        self.assertTrue(data.startswith("@"))
        return Path(data[1:])

    def test_single_contact_body_and_payload_resolution(self):
        with patch.dict(os.environ, ROUTE4ME_API_KEY="offline-key"):
            args = self.example()
        path = self.assert_request(args)
        platform = "Windows" if requests.WINDOWS else "Linux"
        expected_path = requests.ROOT / f"API_5/{platform}/AddressBook/create_address_data.json"
        self.assertEqual(path.resolve(), expected_path.resolve())
        expected = {"address_1": "273 Canal St, New York, NY 10013",
                    "address_alias": "Example contact", "service_time": 300,
                    "cached_lat": 40.7191558, "cached_lng": -74.0011966}
        for platform in ("Linux", "Windows"):
            file = requests.ROOT / f"API_5/{platform}/AddressBook/create_address_data.json"
            data = json.loads(file.read_text(encoding="utf-8"))
            self.assertEqual(data, expected)
            self.assertNotIn("data", data)

    def test_external_payload_path_with_spaces(self):
        with tempfile.TemporaryDirectory(prefix="single address ") as tmp:
            file = Path(tmp) / "custom contact.json"
            file.write_text('{"address_1": "100 Example Street"}', encoding="utf-8")
            with patch.dict(os.environ, ROUTE4ME_API_KEY="offline-key"):
                args = self.example(str(file))
            self.assertEqual(self.assert_request(args), file)

    @unittest.skipIf(requests.WINDOWS, "Bash basename invocation")
    def test_launch_from_script_directory(self):
        script = requests.ROOT / "API_5/Linux/AddressBook/create_address.sh"
        with tempfile.TemporaryDirectory() as tmp:
            record = Path(tmp) / "arguments"
            env = {**os.environ, "PATH": str(self.stubs), "CURL_ARGV_RECORD": str(record),
                   "ROUTE4ME_API_KEY": "offline-key"}
            subprocess.run([shutil.which("bash"), "-eu", script.name],
                           cwd=script.parent, env=env, check=True, timeout=15,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            args, = [json.loads(line) for line in record.read_text(encoding="utf-8").splitlines()]
            path = self.assert_request(args)
            self.assertEqual(path.name, "create_address_data.json")
            self.assertEqual((script.parent / path).resolve(),
                             script.with_name("create_address_data.json").resolve())


if __name__ == "__main__":
    unittest.main()
