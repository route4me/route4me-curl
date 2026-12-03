"""Capture example requests with a local curl replacement on hosted runners."""

import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

import test_example_requests as requests


class VehicleJobs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.stubs = Path(cls.temp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture
    query = requests.ExampleRequests.query

    def run_example(self, folder, name):
        platform, suffix = ("Windows", ".bat") if requests.WINDOWS else ("Linux", ".sh")
        argv, = self.capture(f"API_5/{platform}/{folder}/{name}{suffix}")
        url, = [arg for arg in argv if arg.startswith("https://")]
        return argv, urlsplit(url)

    def test_each_job_url_contains_id_and_no_body(self):
        job = "a1b2c3d4-0000-0000-0000-123456789abc"
        with patch.dict(os.environ, ROUTE4ME_API_KEY="offline-key", ROUTE4ME_VEHICLE_JOB_ID=job):
            for action in ("status", "result"):
                with self.subTest(action=action):
                    argv, url = self.run_example("Vehicles", "get_vehicle_job_" + action)
                    self.assertEqual(url.netloc, "wh.route4me.com")
                    self.assertEqual(url.path, "/modules/api/v5.0/vehicles/job-tracker/" + action + "/" + job)
                    self.assertEqual(self.query(argv), {"api_key": ["offline-key"]})
                    self.assertEqual(argv[argv.index("--request") + 1], "GET")
                    self.assertNotIn("--data-binary", argv)


if __name__ == "__main__":
    unittest.main()
