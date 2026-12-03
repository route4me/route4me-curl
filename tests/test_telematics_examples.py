"""Offline captures of gateway, catalog and vehicle synchronization examples."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from urllib.parse import urlsplit

import test_example_requests as requests


class TelematicsExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="telematics-examples-")
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        requests.install_stubs(cls.stubs)
        # The existing comparison examples also convert a downloaded response.
        # Only the cURL request is under test; no real converter/binary is run.
        if requests.WINDOWS:
            shutil.copyfile(cls.stubs / "timeout.exe", cls.stubs / "jq-win64.exe")
        else:
            for name in ("cat", "jq"):
                stub = cls.stubs / name
                stub.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
                stub.chmod(0o755)

    capture = requests.ExampleRequests.capture
    query = requests.ExampleRequests.query

    def example(self, name, api5=False):
        platform = "Windows" if requests.WINDOWS else "Linux"
        suffix = ".bat" if requests.WINDOWS else ".sh"
        folder = f"API_5/{platform}/Vehicles" if api5 else f"{platform}/Telematics"
        args, = self.capture(f"{folder}/{name}{suffix}")
        return args

    def assert_request(self, args, method, origin, path, query):
        urls = [arg for arg in args if arg.startswith("https://")]
        self.assertEqual(len(urls), 1)
        parsed = urlsplit(urls[0])
        self.assertEqual(parsed.scheme + "://" + parsed.netloc, origin)
        self.assertEqual(parsed.path, path)
        self.assertEqual(args[args.index("-X") + 1], method)
        self.assertEqual(self.query(args), query)

    def payload(self, args, name, api5=False):
        self.assertIn("Content-Type: application/json", args)
        data = args[args.index("--data-binary") + 1]
        self.assertTrue(data.startswith("@"))
        actual = Path(data[1:])
        self.assertTrue(actual.is_absolute())
        platform = "Windows" if requests.WINDOWS else "Linux"
        folder = f"API_5/{platform}/Vehicles" if api5 else f"{platform}/Telematics"
        expected = requests.ROOT / folder / f"{name}_data.json"
        self.assertEqual(actual.resolve(), expected.resolve())
        opposite = "Linux" if requests.WINDOWS else "Windows"
        other = requests.ROOT / folder.replace(platform, opposite) / expected.name
        result = json.loads(actual.read_text(encoding="utf-8"))
        self.assertEqual(result, json.loads(other.read_text(encoding="utf-8")))
        return result

    @unittest.skipIf(requests.WINDOWS, "Bash basename invocation")
    def test_payloads_from_script_directory(self):
        for name, api5 in (("register_connection", False), ("update_connection", False),
                           ("sync_pending_telematics", True)):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                folder = "API_5/Linux/Vehicles" if api5 else "Linux/Telematics"
                script = requests.ROOT / folder / (name + ".sh")
                record = Path(tmp) / "arguments"
                env = {**os.environ, "PATH": str(self.stubs), "CURL_ARGV_RECORD": str(record)}
                subprocess.run([shutil.which("bash"), "-eu", script.name],
                               cwd=script.parent, env=env, check=True, timeout=15,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                args, = [json.loads(line) for line in record.read_text(encoding="utf-8").splitlines()]
                self.payload(args, name, api5=api5)

    def test_member_registration(self):
        args = self.example("register_member")
        self.assert_request(args, "GET", "https://api.route4me.com",
                            "/api.v4/telematics/register.php",
                            {"api_key": ["1" * 32], "member_id": ["1"]})
        self.assertNotIn("--data-binary", args)

    def test_connections(self):
        token = {"api_token": ["REPLACE_WITH_TELEMATICS_API_TOKEN"]}
        connection = {**token, "connection_token": ["REPLACE_WITH_CONNECTION_TOKEN"]}
        for name, method, query, body in (
            ("get_connections", "GET", token, False),
            ("get_connection", "GET", connection, False),
            ("register_connection", "POST", token, True),
            ("update_connection", "PUT", connection, True),
            ("delete_connection", "DELETE", connection, False),
        ):
            with self.subTest(name=name):
                args = self.example(name)
                self.assert_request(args, method, "https://api.route4me.com",
                                    "/api.v4/telematics/connections.php", query)
                if body:
                    self.assertEqual(self.payload(args, name), {
                        "vendor_id": 153,
                        "name": "Example telematics connection",
                        "username": "REPLACE_WITH_VENDOR_USERNAME",
                        "password": "REPLACE_WITH_VENDOR_PASSWORD",
                        "validate_remote_credentials": "true",
                    })
                else:
                    self.assertNotIn("--data-binary", args)

    def test_gateway_vendor_info(self):
        args = self.example("get_vendors_connection_info")
        self.assert_request(args, "GET", "https://api.route4me.com",
                            "/api.v4/telematics/vendors.php",
                            {"api_token": ["REPLACE_WITH_TELEMATICS_API_TOKEN"]})

    def test_existing_catalog_requests(self):
        for name, extra in (
            ("get_vendors", {}),
            ("get_single_vendor", {"vendor_id": ["153"]}),
            ("get_comparisons", {"vendors": ["55,56,57"]}),
        ):
            with self.subTest(name=name):
                args = self.example(name)
                self.assert_request(args, "GET", "https://telematics.route4me.com",
                                    "/api/vendors.php", {"api_key": ["1" * 32], **extra})

    def test_vehicle_synchronization(self):
        name = "sync_pending_telematics"
        args = self.example(name, api5=True)
        self.assert_request(args, "POST", "https://wh.route4me.com",
                            "/modules/api/v5.0/vehicles/sync/pending",
                            {"api_key": ["1" * 32]})
        self.assertEqual(self.payload(args, name, api5=True), {
            "vehicle_alias": "Example telematics vehicle",
            "r4m_telematics_gateway_connection_id": 1,
            "r4m_telematics_gateway_vehicle_id": 2,
            "external_telematics_vehicle_ids": 2,
        })


if __name__ == "__main__":
    unittest.main()
