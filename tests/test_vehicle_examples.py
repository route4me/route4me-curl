"""Capture vehicle example requests without invoking cURL or any provider."""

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


class VehicleExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="vehicle-examples-")
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture
    query = requests.ExampleRequests.query

    def setUp(self):
        env = {key: value for key, value in os.environ.items()
               if not key.startswith("ROUTE4ME_")}
        env["ROUTE4ME_API_KEY"] = "offline-key"
        self.environment = patch.dict(os.environ, env, clear=True)
        self.environment.start()
        self.addCleanup(self.environment.stop)

    def example(self, name, *arguments):
        platform = "Windows" if requests.WINDOWS else "Linux"
        suffix = ".bat" if requests.WINDOWS else ".sh"
        args, = self.capture(f"API_5/{platform}/Vehicles/{name}{suffix}", *arguments)
        return args

    def request(self, args, method, path):
        url, = [arg for arg in args if arg.startswith("https://")]
        parsed = urlsplit(url)
        self.assertEqual(parsed.netloc, "wh.route4me.com")
        self.assertEqual(parsed.path, "/modules/api/v5.0/vehicles" + path)
        self.assertEqual(args[args.index("--request") + 1], method)
        return parsed

    def encoded_fields(self, args):
        return [args[i + 1] for i, arg in enumerate(args) if arg == "--data-urlencode"]

    def test_read_requests_and_encoded_parameters(self):
        cases = (
            ("get_vehicle_track", "/" + "0" * 32 + "/track",
             ["start=2026-01-01", "end=2026-01-02"]),
            ("get_vehicle_by_license_plate", "/license",
             ["vehicle_license_plate=EXAMPLE 1"]),
            ("get_vehicles_paginated", "/paginate",
             ["page=1", "per_page=10", "show=active"]),
        )
        for name, path, fields in cases:
            with self.subTest(name=name):
                args = self.example(name)
                parsed = self.request(args, "GET", path)
                self.assertEqual(parsed.query, "")
                self.assertIn("--get", args)
                self.assertEqual(self.encoded_fields(args), ["api_key=offline-key", *fields])
                self.assertNotIn("--data-binary", args)

    def test_bulk_actions_keep_indexed_ids_in_query(self):
        for action in ("activate", "deactivate", "delete", "restore"):
            with self.subTest(action=action):
                args = self.example("bulk_" + action + "_vehicles")
                self.request(args, "POST", "/bulk/" + action)
                self.assertIn("--get", args)
                self.assertEqual(self.encoded_fields(args), [
                    "api_key=offline-key",
                    "vehicle_ids[0]=" + "0" * 32,
                    "vehicle_ids[1]=" + "1" * 32,
                ])
                self.assertNotIn("--data-binary", args)

    def test_json_requests_resolve_adjacent_payloads(self):
        expected = {
            "search_vehicles": ("/search", {
                "vehicle_ids": ["0" * 32], "lat": 40.777213, "lng": -73.9669,
            }),
            "assign_vehicle": ("/assign", {
                "vehicle_id": "0" * 32, "assigned_member_id": "1",
                "expires_at": "1893456000", "force-assignment": False,
            }),
            "execute_vehicle_order": ("/execute", {
                "vehicle_id": "0" * 32, "lat": 40.777213, "lng": -73.9669,
            }),
            "bulk_update_vehicles": ("/bulk/update", {
                "vehicles": [{"vehicle_id": "0" * 32, "vehicle_alias": "Updated example vehicle"}],
            }),
        }
        for name, (path, payload) in expected.items():
            with self.subTest(name=name):
                args = self.example(name)
                self.request(args, "POST", path)
                self.assertEqual(self.query(args), {"api_key": ["offline-key"]})
                self.assertNotIn("--get", args)
                self.assertIn("Content-Type: application/json", args)
                data = args[args.index("--data-binary") + 1]
                self.assertTrue(data.startswith("@"))
                actual = Path(data[1:])
                self.assertTrue(actual.is_absolute())
                platform = "Windows" if requests.WINDOWS else "Linux"
                expected_path = requests.ROOT / f"API_5/{platform}/Vehicles/{name}_data.json"
                self.assertEqual(actual.resolve(), expected_path.resolve())
                for platform in ("Linux", "Windows"):
                    payload_path = requests.ROOT / f"API_5/{platform}/Vehicles/{name}_data.json"
                    self.assertEqual(json.loads(payload_path.read_text(encoding="utf-8")), payload)

    @unittest.skipIf(requests.WINDOWS, "Bash basename invocation")
    def test_payloads_from_script_directory(self):
        for name in ("assign_vehicle", "bulk_update_vehicles", "execute_vehicle_order", "search_vehicles"):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                script = requests.ROOT / "API_5/Linux/Vehicles" / (name + ".sh")
                record = Path(tmp) / "arguments"
                env = {**os.environ, "PATH": str(self.stubs), "CURL_ARGV_RECORD": str(record)}
                subprocess.run([shutil.which("bash"), "-eu", script.name],
                               cwd=script.parent, env=env, check=True, timeout=15,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                args, = [json.loads(line) for line in record.read_text(encoding="utf-8").splitlines()]
                actual = args[args.index("--data-binary") + 1]
                self.assertEqual(actual, "@" + str(script.with_name(name + "_data.json")))

    def test_environment_and_payload_file_overrides(self):
        with patch.dict(os.environ, ROUTE4ME_LICENSE_PLATE="Example & Fleet #1"):
            args = self.example("get_vehicle_by_license_plate")
            self.assertEqual(self.encoded_fields(args), [
                "api_key=offline-key", "vehicle_license_plate=Example & Fleet #1",
            ])
        with patch.dict(os.environ, ROUTE4ME_VEHICLE_ID="2" * 32,
                        ROUTE4ME_SECOND_VEHICLE_ID="3" * 32):
            args = self.example("bulk_delete_vehicles")
            self.assertEqual(self.encoded_fields(args)[1:],
                             ["vehicle_ids[0]=" + "2" * 32, "vehicle_ids[1]=" + "3" * 32])
            args = self.example("get_vehicle_track")
            self.request(args, "GET", "/" + "2" * 32 + "/track")
        with tempfile.TemporaryDirectory(prefix="vehicle payload ") as tmp:
            payload = Path(tmp) / "custom payload.json"
            payload.write_text('{"vehicles": []}', encoding="utf-8")
            args = self.example("bulk_update_vehicles", str(payload))
            self.assertEqual(args[args.index("--data-binary") + 1], "@" + str(payload))

    def test_existing_vehicle_list_requests(self):
        platform = "Windows" if requests.WINDOWS else "Linux"
        suffix = ".bat" if requests.WINDOWS else ".sh"
        args, = self.capture(f"{platform}/Vehicles/get_vehicles{suffix}")
        self.assertEqual(self.query(args), {
            "api_key": ["1" * 32], "with_pagination": ["true"], "page": ["2"], "perPage": ["10"],
        })
        url, = [arg for arg in args if arg.startswith("https://")]
        self.assertEqual(urlsplit(url).path, "/modules/api/vehicles")
        self.assertEqual(args[args.index("-X") + 1], "GET")
        args, = self.capture(f"API_5/{platform}/Vehicles/CreateAndManageVehicles/get_vehicles{suffix}")
        self.assertEqual(self.query(args), {
            "api_key": ["1" * 32], "show": ["active"], "search_query": ["Medium"],
        })
        url, = [arg for arg in args if arg.startswith("https://")]
        self.assertEqual(urlsplit(url).path, "/modules/api/v5.0/vehicles")
        self.assertEqual(args[args.index("-X") + 1], "GET")


if __name__ == "__main__":
    unittest.main()
