"""Offline request-contract coverage for both route-status example platforms."""

import json
from pathlib import Path
import tempfile
import unittest
from urllib.parse import urlsplit

import test_example_requests as examples


class RouteStatusExamples(unittest.TestCase):
    capture = examples.ExampleRequests.capture
    query = examples.ExampleRequests.query

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        examples.install_stubs(cls.stubs)

    def test_route_status_operations(self):
        platform = "Windows" if examples.WINDOWS else "Linux"
        extension = "bat" if examples.WINDOWS else "sh"
        cases = (
            ("get_route_status", "GET", ""),
            ("get_route_status_history", "GET", "/history"),
            ("rollback_route_status", "GET", "/rollback"),
            ("update_route_status", "POST", ""),
            ("set_planned_route_status", "POST", "/planned"),
        )
        for operation, method, suffix in cases:
            with self.subTest(operation=operation):
                args, = self.capture(f"API_5/{platform}/RouteStatus/{operation}.{extension}")
                self.assertEqual(args[args.index("-X") + 1], method)
                self.assertEqual(self.query(args), {"api_key": ["1" * 32]})
                urls = [arg for arg in args if arg.startswith("https://")]
                self.assertEqual(len(urls), 1)
                url = urlsplit(urls[0])
                self.assertEqual(url.netloc, "wh.route4me.com")
                expected = "/modules/api/v5.0/route-status"
                if suffix != "/planned":
                    expected += "/" + "1" * 32
                self.assertEqual(url.path, expected + suffix)
                if method == "GET":
                    self.assertNotIn("-d", args)
                    continue
                headers = [args[i + 1] for i, arg in enumerate(args) if arg == "-H"]
                self.assertIn("Content-Type: application/json", headers)
                data = args[args.index("-d") + 1]
                self.assertTrue(data.startswith("@"))
                path = Path(data[1:])
                self.assertTrue(path.is_absolute())
                payload = json.loads(path.read_text(encoding="utf-8"))
                if suffix == "/planned":
                    self.assertEqual(payload, {"route_ids": ["1" * 32]})
                else:
                    self.assertEqual(set(payload), {"status", "lat", "lng", "event_timestamp"})
                    self.assertEqual(payload["status"], "started")
                    self.assertTrue(-90 <= payload["lat"] <= 90)
                    self.assertTrue(-180 <= payload["lng"] <= 180)
                    self.assertIsInstance(payload["event_timestamp"], int)


if __name__ == "__main__":
    unittest.main()
