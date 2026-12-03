"""Offline location-type request construction on Linux and Windows."""

import json
from pathlib import Path
import tempfile
import unittest

import test_example_requests as requests


class LocationTypeExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="location type stubs ")
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture

    def test_methods_paths_and_update_payload(self):
        platform = "Windows" if requests.WINDOWS else "Linux"
        extension = ".bat" if requests.WINDOWS else ".sh"
        base = "https://wh.route4me.com/modules/api/v5.0/address-book/locations/types"
        cases = [("get_location_types", "GET", ""),
                 ("get_location_type", "GET", "/example-location-type-id"),
                 ("update_location_type", "PUT", "/example-location-type-id"),
                 ("delete_location_type", "DELETE", "/example-location-type-id")]
        for name, method, suffix in cases:
            with self.subTest(name=name):
                source = "API_5/" + platform + "/LocationTypes/" + name + extension
                args, = self.capture(source)
                self.assertEqual(args[args.index("-X") + 1], method)
                urls = [arg for arg in args if arg.startswith("https://")]
                self.assertEqual(urls, [base + suffix + "?api_key=" + "1" * 32])
                self.assertIn("Accept: application/json", args)
                if method != "PUT":
                    self.assertNotIn("--data-binary", args)
                    continue
                self.assertIn("Content-Type: application/json", args)
                payload_arg = args[args.index("--data-binary") + 1]
                self.assertTrue(payload_arg.startswith("@"))
                payload_path = Path(payload_arg[1:])
                self.assertTrue(payload_path.is_absolute())
                self.assertEqual(payload_path.resolve(), (requests.ROOT / source).with_name(
                    "update_location_type_data.json").resolve())
                payload = json.loads(payload_path.read_text())
                self.assertEqual(set(payload), {"name", "description", "is_parent_type", "is_child_type"})
                self.assertEqual(payload["name"], "Example warehouse")
                self.assertIs(payload["is_parent_type"], False)
                self.assertIs(payload["is_child_type"], True)


if __name__ == "__main__":
    unittest.main()
