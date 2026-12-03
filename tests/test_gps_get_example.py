"""Capture the explicit Python-style GPS GET request without network calls."""

import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

import test_example_requests as requests


class GPSGetExample(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="gps-get-")
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture
    query = requests.ExampleRequests.query

    def example(self, name):
        platform = "Windows" if requests.WINDOWS else "Linux"
        suffix = ".bat" if requests.WINDOWS else ".sh"
        args, = self.capture(f"{platform}/Tracking/{name}{suffix}")
        return args

    def test_get_carries_every_required_python_parameter_in_query(self):
        values = {
            "ROUTE4ME_API_KEY": "offline-key",
            "ROUTE4ME_MEMBER_ID": "73",
            "ROUTE4ME_ROUTE_ID": "2" * 32,
            "ROUTE4ME_COURSE": "90",
            "ROUTE4ME_SPEED": "12.5",
            "ROUTE4ME_LAT": "40.777213",
            "ROUTE4ME_LNG": "-73.9669",
            "ROUTE4ME_DEVICE_TYPE": "android_phone",
            "ROUTE4ME_DEVICE_GUID": "offline + / & ?#",
            "ROUTE4ME_DEVICE_TIMESTAMP": "1767225600",
        }
        with patch.dict(os.environ, values):
            args = self.example("set_gps_position_get")
        url, = [arg for arg in args if arg.startswith("https://")]
        parsed = urlsplit(url)
        self.assertEqual(parsed.netloc, "api.route4me.com")
        self.assertEqual(parsed.path, "/track/set.php")
        self.assertEqual(parsed.query, "")
        self.assertEqual(args[args.index("--request") + 1], "GET")
        self.assertIn("--get", args)
        fields = [args[i + 1] for i, arg in enumerate(args) if arg == "--data-urlencode"]
        self.assertEqual(fields, [
            "api_key=offline-key", "format=json", "member_id=73", "route_id=" + "2" * 32,
            "course=90", "speed=12.5", "lat=40.777213", "lng=-73.9669",
            "device_type=android_phone", "device_guid=offline + / & ?#",
            "device_timestamp=1767225600",
        ])
        for body_flag in ("-d", "--data", "--data-binary", "--form", "-F"):
            self.assertNotIn(body_flag, args)
        self.assertEqual(args[args.index("-o") + 1], "set_gps_position_get_RESPONSE.json")

    def test_existing_post_variant_stays_available(self):
        args = self.example("set_gps_position")
        url, = [arg for arg in args if arg.startswith("https://")]
        self.assertEqual(urlsplit(url).netloc, "api.route4me.com")
        self.assertEqual(urlsplit(url).path, "/track/set.php")
        self.assertEqual(args[args.index("-X") + 1], "POST")
        self.assertNotIn("--get", args)
        self.assertEqual(self.query(args)["member_id"], ["1"])


if __name__ == "__main__":
    unittest.main()
