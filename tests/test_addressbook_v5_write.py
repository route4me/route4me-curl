"""Capture address-book mutation/export examples without contacting the API."""

import json
from pathlib import Path
import unittest
from urllib.parse import urlsplit

from test_example_requests import ExampleRequests, ROOT, WINDOWS


class AddressBookV5Write(ExampleRequests):
    def test_request_contracts(self):
        cases = {
            "create_addresses": ("POST", "batch-create", {"data"}),
            "update_address": ("PUT", "4623361", {"first_name", "service_time"}),
            "update_addresses": ("PUT", "batch-update", {"address_ids", "first_name", "service_time"}),
            "update_addresses_by_areas": ("PUT", "update-by-areas", {"filter", "data"}),
            "delete_addresses": ("DELETE", "delete", {"address_ids"}),
            "delete_addresses_by_areas": ("DELETE", "delete-by-areas", {"filter"}),
            "export_addresses_by_ids": ("POST", "export", {"ids", "filename"}),
            "export_addresses_by_areas": ("POST", "export-by-areas", {"filter"}),
            "export_addresses_by_area_ids": ("POST", "export-by-area-ids", {"territory_ids", "filename"}),
        }
        for name, (method, endpoint, keys) in cases.items():
            with self.subTest(name=name):
                platform = "Windows" if WINDOWS else "Linux"
                script = "API_5/" + platform + "/AddressBook/" + name + (".bat" if WINDOWS else ".sh")
                args, = self.capture(script)
                self.assertEqual(args[args.index("-X") + 1], method)
                self.assertIn("Accept: application/json", args)
                self.assertIn("Content-Type: application/json", args)
                self.assertNotIn("-k", args)
                self.assertEqual(args[args.index("-o") + 1], name + "_RESPONSE.json")
                urls = [arg for arg in args if arg.startswith("https://")]
                self.assertEqual(len(urls), 1)
                self.assertEqual(urlsplit(urls[0]).netloc, "wh.route4me.com")
                self.assertEqual(urlsplit(urls[0]).path,
                                 "/modules/api/v5.0/address-book/addresses/" + endpoint)
                self.assertEqual(self.query(args), {"api_key": ["11111111111111111111111111111111"]})
                payload_arg = args[args.index("--data-binary") + 1]
                self.assertTrue(payload_arg.startswith("@"))
                payload_path = Path(payload_arg[1:])
                self.assertEqual(payload_path.resolve(),
                                 ((ROOT / script).parent / (name + "_data.json")).resolve())
                payload = json.loads(payload_path.read_text(encoding="utf-8"))
                self.assertEqual(set(payload), keys)
                if "address_ids" in payload:
                    self.assertEqual(payload["address_ids"], [4623361, 6281217])
                if name == "create_addresses":
                    self.assertEqual(len(payload["data"]), 1)
                    self.assertEqual(payload["data"][0]["address_1"], "273 Canal St, New York, NY 10013")
                    self.assertEqual(payload["data"][0]["service_time"], 300)
                if name.startswith("update_address") and "service_time" in payload:
                    self.assertEqual(payload["service_time"], 300)
                    self.assertEqual(payload["first_name"], "Updated example")
                if name == "update_addresses_by_areas":
                    self.assertEqual(payload["data"], {"first_name": "Updated example"})
                if "filter" in payload:
                    self.assertEqual(payload["filter"]["selected_areas"], [{"type": "circle", "value": {
                        "center": {"lat": 40.7191558, "lng": -74.0011966}, "distance": 1000}}])
                if name == "export_addresses_by_ids":
                    self.assertEqual(payload["ids"], [4623361, 6281217])
                    self.assertEqual(payload["filename"], "example-addresses.csv")
                if name == "export_addresses_by_areas":
                    self.assertEqual(payload["filter"]["filename"], "example-area-addresses.csv")
                if name == "export_addresses_by_area_ids":
                    self.assertEqual(payload["territory_ids"], ["11111111111111111111111111111111"])
                    self.assertEqual(payload["filename"], "example-territory-addresses.csv")


if __name__ == "__main__":
    unittest.main(defaultTest="AddressBookV5Write.test_request_contracts")
