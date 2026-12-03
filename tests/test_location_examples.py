"""Offline coverage of the seven distinct location request contracts."""

import json
from pathlib import Path
import tempfile
import unittest

import test_example_requests as requests


class LocationExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="location stubs ")
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture

    def test_location_methods_routes_and_json(self):
        platform = "Windows" if requests.WINDOWS else "Linux"
        other = "Linux" if requests.WINDOWS else "Windows"
        extension = ".bat" if requests.WINDOWS else ".sh"
        base = "https://wh.route4me.com/modules/api/v5.0/address-book/locations/"
        cases = [
            ("get_locations_combined", "list/combined", {"page": 1, "per_page": 10}),
            ("get_locations_list", "list", {"page": 1, "per_page": 10}),
            ("get_locations_clustering", "clustering", {"clustering": {"zoom": 10}, "with_clusters": True}),
            ("get_locations_heatmap", "heatmap", {"zoom": 10}),
            ("get_locations_territories", "territories", {"territories_page": 1, "territories_per_page": 10}),
            ("get_locations_export_columns", "export/columns", {}),
            ("export_locations", "export", {"format": "csv", "filename": "locations_export",
                                               "tz": "America/New_York"}),
        ]
        for name, suffix, expected in cases:
            with self.subTest(name=name):
                source = "API_5/" + platform + "/Locations/" + name + extension
                args, = self.capture(source)
                self.assertEqual(args[args.index("-X") + 1], "POST")
                urls = [arg for arg in args if arg.startswith("https://")]
                self.assertEqual(urls, [base + suffix + "?api_key=" + "1" * 32])
                self.assertIn("Content-Type: application/json", args)
                self.assertIn("Accept: application/json", args)
                payload_arg = args[args.index("--data-binary") + 1]
                self.assertTrue(payload_arg.startswith("@"))
                payload_path = Path(payload_arg[1:])
                self.assertTrue(payload_path.is_absolute())
                self.assertEqual(payload_path.resolve(), (requests.ROOT / source).with_name(
                    name + "_data.json").resolve())
                payload = json.loads(payload_path.read_text())
                self.assertIsInstance(payload["filters"], dict)
                for key, value in expected.items():
                    self.assertEqual(payload[key], value)
                counterpart = requests.ROOT / "API_5" / other / "Locations" / (name + "_data.json")
                self.assertEqual(payload, json.loads(counterpart.read_text()))
                if name == "export_locations":
                    self.assertEqual(payload["columns"], ["address_id", "address_1", "address_alias", "lat", "lng"])
                    self.assertEqual(args[args.index("-D") + 1], "export_locations_HEADERS.txt")


if __name__ == "__main__":
    unittest.main()
