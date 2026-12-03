"""Offline checks for optimization-profile examples on both platforms."""

import json
from pathlib import Path
import tempfile
import unittest
from urllib.parse import urlsplit

import test_example_requests as examples


class OptimizationProfileExamples(unittest.TestCase):
    capture = examples.ExampleRequests.capture
    query = examples.ExampleRequests.query

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        examples.install_stubs(cls.stubs)

    def test_profile_operations(self):
        platform = "Windows" if examples.WINDOWS else "Linux"
        extension = "bat" if examples.WINDOWS else "sh"
        profile_id = "00000000-0000-0000-0000-000000000001"
        cases = (
            ("get_optimization_profiles", "GET", "/data-list"),
            ("get_optimization_profile", "GET", "/" + profile_id),
            ("delete_optimization_profile", "DELETE", "/" + profile_id),
            ("update_optimization_profile", "PUT", "/" + profile_id),
            ("save_optimization_profile_entities", "POST", "/save-entities"),
            ("delete_optimization_profile_entities", "POST", "/delete-entities"),
        )
        for operation, method, suffix in cases:
            with self.subTest(operation=operation):
                args, = self.capture(f"API_5/{platform}/OptimizationProfiles/{operation}.{extension}")
                self.assertEqual(args[args.index("-X") + 1], method)
                self.assertEqual(self.query(args), {"api_key": ["1" * 32]})
                urls = [arg for arg in args if arg.startswith("https://")]
                self.assertEqual(len(urls), 1)
                url = urlsplit(urls[0])
                self.assertEqual(url.netloc, "wh.route4me.com")
                self.assertEqual(url.path, "/modules/api/v5.0/optimization-profiles" + suffix)
                if method in ("GET", "DELETE"):
                    self.assertNotIn("-d", args)
                    continue
                headers = [args[i + 1] for i, arg in enumerate(args) if arg == "-H"]
                self.assertIn("Content-Type: application/json", headers)
                data = args[args.index("-d") + 1]
                self.assertTrue(data.startswith("@"))
                path = Path(data[1:])
                self.assertTrue(path.is_absolute())
                payload = json.loads(path.read_text(encoding="utf-8"))
                if method == "PUT":
                    self.assertTrue(payload["profile_name"])
                    self.assertIs(payload["append_date_to_route_name"], True)
                else:
                    item, = payload["items"]
                    self.assertEqual(item["id"], profile_id)
                    if suffix == "/save-entities":
                        self.assertEqual(item["guid"], "eaa")
                        part, = item["parts"]
                        self.assertEqual(part["guid"], "pav")
                        self.assertEqual(part["data"], {"append_date_to_route_name": True})
                    else:
                        self.assertEqual(set(item), {"id"})


if __name__ == "__main__":
    unittest.main()
