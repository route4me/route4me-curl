"""Capture example requests with a local curl replacement on hosted runners."""

import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

import test_example_requests as requests


class AutomaticTerritories(unittest.TestCase):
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

    def test_create_status_and_result(self):
        job = "offline-job"
        addresses = [{"id": "1", "lat": 39.96, "lng": -83.01},
                     {"id": "2", "lat": 39.97, "lng": -83.03}]
        payload = {"addresses": addresses, "mode": 0, "params": []}
        with tempfile.TemporaryDirectory() as directory, patch.dict(
            os.environ, ROUTE4ME_API_KEY="offline-key", ROUTE4ME_TERRITORY_JOB_ID=job,
        ):
            path = Path(directory) / "territory addresses.json"
            path.write_text(json.dumps(payload), encoding="utf-8")
            cases = [
                ("create_automatic_territories_job", "POST", "", (str(path),)),
                ("get_automatic_territories_job_status", "GET", "/job-tracker/status/" + job, ()),
                ("get_automatic_territories_job_result", "GET", "/job-tracker/result/" + job, ()),
            ]
            for name, method, suffix, args in cases:
                with self.subTest(name=name):
                    argv, url = self.run_example("Territories", name, *args)
                    self.assertEqual(url.netloc, "wh.route4me.com")
                    self.assertEqual(url.path, "/modules/api/v5.0/automatic-territories" + suffix)
                    self.assertEqual(self.query(argv), {"api_key": ["offline-key"]})
                    self.assertEqual(argv[argv.index("--request") + 1], method)
                    if method == "POST":
                        body = argv[argv.index("--data-binary") + 1]
                        self.assertEqual(body, "@" + str(path))
                        self.assertEqual(json.loads(Path(body[1:]).read_text(encoding="utf-8")), payload)
                    else:
                        self.assertNotIn("--data-binary", argv)


if __name__ == "__main__":
    unittest.main()
