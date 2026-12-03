"""Offline contract coverage for all four route-break modes on both platforms."""

import json
from pathlib import Path
import tempfile
import unittest
from urllib.parse import urlsplit

import test_example_requests as examples


class RouteBreakExamples(unittest.TestCase):
    capture = examples.ExampleRequests.capture
    query = examples.ExampleRequests.query

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        examples.install_stubs(cls.stubs)

    def test_break_modes(self):
        platform = "Windows" if examples.WINDOWS else "Linux"
        extension = "bat" if examples.WINDOWS else "sh"
        cases = (
            ("travel_time", "certain_number_of_travel_time", 1800),
            ("locations", "certain_number_of_locations", 7),
            ("service_time", "certain_number_of_service_time", 3600),
            ("elapsed_time", "certain_number_of_total_elapsed_time", 3600),
        )
        for mode, break_type, threshold in cases:
            with self.subTest(mode=mode):
                args, = self.capture(f"API_5/{platform}/RouteBreaks/insert_break_after_{mode}.{extension}")
                self.assertEqual(args[args.index("-X") + 1], "POST")
                self.assertEqual(self.query(args), {"api_key": ["1" * 32]})
                urls = [arg for arg in args if arg.startswith("https://")]
                self.assertEqual(len(urls), 1)
                url = urlsplit(urls[0])
                self.assertEqual(url.netloc, "wh.route4me.com")
                self.assertEqual(url.path, "/modules/api/v5.0/route-breaks")
                headers = [args[i + 1] for i, arg in enumerate(args) if arg == "-H"]
                self.assertIn("Content-Type: application/json", headers)
                data = args[args.index("-d") + 1]
                self.assertTrue(data.startswith("@"))
                path = Path(data[1:])
                self.assertTrue(path.is_absolute())
                payload = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(set(payload), {"route_id", "breaks", "replace_existing_breaks"})
                self.assertEqual(payload["route_id"], ["1" * 32])
                self.assertIs(payload["replace_existing_breaks"], False)
                route_break, = payload["breaks"]
                self.assertEqual(route_break, {"type": break_type, "duration": 900, "params": [threshold]})


if __name__ == "__main__":
    unittest.main()
