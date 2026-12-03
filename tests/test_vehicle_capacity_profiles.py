"""Capture example requests with a local curl replacement on hosted runners."""

import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

import test_example_requests as requests


class VehicleCapacityProfileExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.stubs = Path(cls.temp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture
    query = requests.ExampleRequests.query

    def run_example(self, folder, name, *args):
        platform, suffix = ("Windows", ".bat") if requests.WINDOWS else ("Linux", ".sh")
        argv, = self.capture(f"API_5/{platform}/{folder}/{name}{suffix}", *args)
        url, = [arg for arg in argv if arg.startswith("https://")]
        return argv, urlsplit(url)

    def test_profile_requests(self):
        create = {"name": "Example capacity", "max_volume": 25, "max_weight": 1000, "max_items_number": 100, "max_revenue": 250, "max_volume_unit": "m3", "max_weight_unit": "kg"}
        update = {"name": "Updated capacity", "max_items_number": 90}
        cases = [
            ("list_vehicle_capacity_profiles", "GET", "", None),
            ("get_vehicle_capacity_profile", "GET", "/73", None),
            ("create_vehicle_capacity_profile", "POST", "", create),
            ("update_vehicle_capacity_profile", "PATCH", "/73", update),
            ("delete_vehicle_capacity_profile", "DELETE", "/73", None),
        ]
        with tempfile.TemporaryDirectory() as directory, patch.dict(
            os.environ, ROUTE4ME_API_KEY="offline-key", ROUTE4ME_VEHICLE_CAPACITY_PROFILE_ID="73",
        ):
            file = Path(directory) / "profile data.json"
            for name, method, suffix, body in cases:
                with self.subTest(name=name):
                    arguments = ()
                    if body is not None:
                        file.write_text(json.dumps(body), encoding="utf-8")
                        arguments = (str(file),)
                    argv, url = self.run_example("Vehicles", name, *arguments)
                    self.assertEqual(url.netloc, "wh.route4me.com")
                    self.assertEqual(url.path, "/modules/api/v5.0/vehicle-capacity-profiles" + suffix)
                    self.assertEqual(self.query(argv), {"api_key": ["offline-key"]})
                    self.assertEqual(argv[argv.index("--request") + 1], method)
                    if body is None:
                        self.assertNotIn("--data-binary", argv)
                        continue
                    self.assertIn("Content-Type: application/json", argv)
                    argument = argv[argv.index("--data-binary") + 1]
                    self.assertEqual(argument, "@" + str(file))
                    self.assertEqual(json.loads(Path(argument[1:]).read_text(encoding="utf-8")), body)


if __name__ == "__main__":
    unittest.main()
