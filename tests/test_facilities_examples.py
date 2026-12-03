"""Verify facilities request construction on hosted Linux and Windows."""

import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

import test_example_requests as requests


class FacilitiesExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="facility capture ")
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture
    query = requests.ExampleRequests.query

    def script(self, name):
        platform, extension = ("Windows", ".bat") if requests.WINDOWS else ("Linux", ".sh")
        return "API_5/" + platform + "/Facilities/" + name + extension

    def test_all_six_requests(self):
        cases = [
            ("get_facilities", "GET", ""),
            ("get_facility", "GET", "/example-facility-id"),
            ("delete_facility", "DELETE", "/example-facility-id"),
            ("update_facility", "PUT", "/example-facility-id"),
            ("get_facility_types", "GET", "/types"),
            ("get_facility_type", "GET", "/types/7"),
        ]
        environment = {"ROUTE4ME_API_KEY": "offline-test-key",
                       "ROUTE4ME_FACILITY_ID": "example-facility-id",
                       "ROUTE4ME_FACILITY_TYPE_ID": "7"}
        with patch.dict(os.environ, environment):
            for name, method, suffix in cases:
                with self.subTest(name=name):
                    args, = self.capture(self.script(name))
                    self.assertEqual(args[args.index("--request") + 1], method)
                    url, = [arg for arg in args if arg.startswith("https://")]
                    self.assertEqual(urlsplit(url).netloc, "wh.route4me.com")
                    self.assertEqual(urlsplit(url).path, "/modules/api/v5.0/facilities" + suffix)
                    query = {"api_key": ["offline-test-key"]}
                    if name == "get_facilities":
                        query.update(page=["1"], per_page=["10"])
                    self.assertEqual(self.query(args), query)
                    self.assertIn("Accept: application/json", args)
                    self.assertNotIn("-k", args)
                    if name == "update_facility":
                        self.assertIn("Content-Type: application/json", args)
                        payload_arg = args[args.index("--data-binary") + 1]
                        self.assertTrue(payload_arg.startswith("@"))
                        payload = Path(payload_arg[1:])
                        self.assertTrue(payload.is_absolute())
                        self.assertEqual(json.loads(payload.read_text()),
                                         {"facility_alias": "Updated warehouse"})
                    else:
                        self.assertNotIn("--data-binary", args)

    def test_missing_key_stops_before_request(self):
        environment = {name: value for name, value in os.environ.items()
                       if name != "ROUTE4ME_API_KEY"}
        with patch.dict(os.environ, environment, clear=True):
            with self.assertRaises(subprocess.CalledProcessError):
                self.capture(self.script("get_facilities"))


if __name__ == "__main__":
    unittest.main()
