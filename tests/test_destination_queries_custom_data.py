"""Exercise destination queries and route custom data with a recording cURL."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from urllib.parse import urlsplit

import test_example_requests as examples


class DestinationQueriesAndCustomData(unittest.TestCase):
    capture = examples.ExampleRequests.capture
    query = examples.ExampleRequests.query

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        examples.install_stubs(cls.stubs)

    def test_request_contracts(self):
        platform = "Windows" if examples.WINDOWS else "Linux"
        extension = "bat" if examples.WINDOWS else "sh"
        route_id = "1" * 32
        cases = (
            ("RouteDestinations", "get_destination", "GET", "route-destinations/12345"),
            ("RouteDestinations", "get_destination_by_label_code", "GET", "route-destinations/sorting"),
            ("RouteDestinations", "get_destination_columns", "GET", "route-destinations/columns"),
            ("RouteDestinations", "get_destination_fields", "GET", "route-destinations/list/fields"),
            ("RouteDestinations", "get_destinations_by_order", "GET",
             "route-destinations/order/11111111-1111-4111-8111-111111111111"),
            ("RouteDestinations", "get_destinations_list", "POST", "route-destinations/list"),
            ("RouteDestinations", "get_destination_sequence", "POST", "route-destinations/sequence"),
            ("Routes", "get_route_custom_data", "GET", f"routes/{route_id}/custom-data"),
            ("Routes", "update_route_custom_data", "PUT", f"routes/{route_id}/custom-data"),
            ("Routes", "get_route_custom_data_keys", "GET", "routes/custom-data/keys"),
        )
        filters = {
            "get_destination_by_label_code": ["label_code=BOX 123 & fragile"],
            "get_destination_columns": ["columns_configurator_key=route_columns_config_key"],
        }
        payloads = {
            "get_destinations_list": {
                "filters": {"route_id": route_id},
                "fields": ["route_destination_id", "destination_name", "sequence_no"],
                "page": 1, "per_page": 100,
            },
            "get_destination_sequence": {"coordinates": [
                {"lat": 50.4501, "lng": 30.5234},
                {"lat": 51.5074, "lng": -0.1278},
                {"lat": 48.8566, "lng": 2.3522},
                {"lat": 52.52, "lng": 13.405},
            ]},
            "update_route_custom_data": {"service_level": "priority", "purchase_order": "PO 123"},
        }
        for folder, name, method, path in cases:
            with self.subTest(operation=name):
                args, = self.capture(f"API_5/{platform}/{folder}/{name}.{extension}")
                self.assertEqual(args[args.index("-X") + 1], method)
                self.assertEqual(args[args.index("-o") + 1], name + "_RESPONSE.json")
                self.assertEqual(self.query(args), {"api_key": ["1" * 32]})
                urls = [arg for arg in args if arg.startswith("https://")]
                self.assertEqual(len(urls), 1)
                url = urlsplit(urls[0])
                self.assertEqual(url.netloc, "wh.route4me.com")
                self.assertEqual(url.path, "/modules/api/v5.0/" + path)
                encoded = [args[i + 1] for i, arg in enumerate(args) if arg == "--data-urlencode"]
                self.assertEqual(encoded, filters.get(name, []))
                self.assertEqual("--get" in args, name in filters)
                headers = [args[i + 1] for i, arg in enumerate(args) if arg == "-H"]
                self.assertIn("Accept: application/json", headers)
                self.assertNotIn("-k", args)
                if name not in payloads:
                    self.assertNotIn("-d", args)
                    continue
                self.assertIn("Content-Type: application/json", headers)
                data = args[args.index("-d") + 1]
                self.assertTrue(data.startswith("@"))
                data_path = Path(data[1:])
                self.assertTrue(data_path.is_absolute())
                payload = json.loads(data_path.read_text(encoding="utf-8"))
                self.assertEqual(payload, payloads[name])


    @unittest.skipIf(examples.WINDOWS, "Bash example")
    def test_default_payload_when_launched_by_filename(self):
        folder = examples.ROOT / "API_5/Linux/RouteDestinations"
        with tempfile.TemporaryDirectory() as directory:
            record = Path(directory) / "arguments.jsonl"
            env = {**os.environ, "CURL_ARGV_RECORD": str(record), "PATH": str(self.stubs)}
            subprocess.run([shutil.which("bash"), "-eu", "get_destinations_list.sh"],
                           cwd=folder, env=env, check=True, timeout=15)
            args = json.loads(record.read_text(encoding="utf-8"))
        self.assertEqual(args[args.index("-d") + 1],
                         "@" + str(folder / "get_destinations_list_data.json"))


if __name__ == "__main__":
    unittest.main()
