"""Capture example requests with a local curl replacement on hosted runners."""

import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

import test_example_requests as requests


class RouteStopStatus(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.stubs = Path(cls.temp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture
    query = requests.ExampleRequests.query

    def run_example(self, folder, name, payload):
        platform, suffix = ("Windows", ".bat") if requests.WINDOWS else ("Linux", ".sh")
        argv, = self.capture(f"API_5/{platform}/{folder}/{name}{suffix}", str(payload))
        url, = [arg for arg in argv if arg.startswith("https://")]
        return argv, urlsplit(url)

    def test_status_body_and_method(self):
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / "selected stops.json"
            file.write_text('{"destination_ids":[12345,67890],"status":"Completed"}', encoding="utf-8")
            with patch.dict(os.environ, ROUTE4ME_API_KEY="offline-key"):
                argv, url = self.run_example("Routes", "update_route_stop_status", file)
            self.assertEqual(url.netloc, "wh.route4me.com")
            self.assertEqual(url.path, "/modules/api/v5.0/route-stop-status")
            self.assertEqual(self.query(argv), {"api_key": ["offline-key"]})
            self.assertEqual(argv[argv.index("--request") + 1], "POST")
            self.assertIn("Content-Type: application/json", argv)
            argument = argv[argv.index("--data-binary") + 1]
            self.assertEqual(argument, "@" + str(file))
            self.assertEqual(json.loads(Path(argument[1:]).read_text(encoding="utf-8")),
                             {"destination_ids": [12345, 67890], "status": "Completed"})


if __name__ == "__main__":
    unittest.main()
