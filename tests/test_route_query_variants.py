"""Capture fallback, filtered and list route queries without provider calls."""

import json
from pathlib import Path
import tempfile
import unittest
from urllib.parse import urlsplit

import test_example_requests as examples


class RouteQueryVariants(unittest.TestCase):
    capture = examples.ExampleRequests.capture
    query = examples.ExampleRequests.query

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        examples.install_stubs(cls.stubs)

    def test_route_query_contracts(self):
        platform, extension = ("Windows", "bat") if examples.WINDOWS else ("Linux", "sh")
        cases = (
            ("get_routes_fallback_datatable", "/modules/api/v5.0/routes/fallback/datatable", {
                "page": 1, "per_page": 20, "timezone": "UTC",
            }),
            ("get_routes_by_timezone", "/modules/api/v5.1/routes", {
                "filters": {"query": "", "schedule_date": ["2030-01-01", "2030-01-31"]},
                "order_by": [["route_created_unix", "desc"]],
                "timezone": "UTC", "page": 1, "per_page": 30,
            }),
            ("get_routes_by_created_date", "/modules/api/v5.1/routes", {
                "page": 1, "per_page": 20,
                "filters": {"created_date": ["2030-01-01", "2030-01-31"]},
            }),
            ("get_routes_list", "/modules/api/v5.0/routes/list", {
                "filters": {"route_id": "1" * 32},
            }),
        )
        for name, path, expected_payload in cases:
            with self.subTest(operation=name):
                args, = self.capture(f"API_5/{platform}/Routes/{name}.{extension}")
                self.assertEqual(args[args.index("-X") + 1], "POST")
                self.assertEqual(args[args.index("-o") + 1], name + "_RESPONSE.json")
                url, = [arg for arg in args if arg.startswith("https://")]
                self.assertEqual(urlsplit(url).netloc, "wh.route4me.com")
                self.assertEqual(urlsplit(url).path, path)
                self.assertEqual(self.query(args), {"api_key": ["1" * 32]})
                self.assertNotIn("--get", args)
                self.assertNotIn("-k", args)
                headers = [args[i + 1] for i, arg in enumerate(args) if arg == "-H"]
                self.assertIn("Accept: application/json", headers)
                self.assertIn("Content-Type: application/json", headers)
                data = args[args.index("-d") + 1]
                self.assertTrue(data.startswith("@"))
                payload_path = Path(data[1:])
                self.assertTrue(payload_path.is_absolute())
                self.assertEqual(payload_path.name, name + "_data.json")
                self.assertEqual(json.loads(payload_path.read_text(encoding="utf-8")), expected_payload)


if __name__ == "__main__":
    unittest.main()
