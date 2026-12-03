"""Execute v5 read examples with offline cURL argument capture."""

import json
from pathlib import Path
import unittest
from urllib.parse import urlsplit

from test_example_requests import ExampleRequests, ROOT, WINDOWS


class AddressBookV5Read(ExampleRequests):
    def test_get_requests(self):
        cases = {
            "list_addresses": ("index/all", ["offset=0", "limit=10", "display=all"]),
            "list_addresses_paginated": ("index/pagination", ["page=1", "per_page=10", "display=all"]),
            "get_address_clusters": ("index/clustering", ["query=Main Street", "display=all"]),
            "find_address": ("show", ["address_id=4623361"]),
            "get_address_custom_fields": ("custom-fields", []),
            "get_depot_addresses": ("depots", []),
            "get_address_job_status": ("job-tracker/status/00000000-0000-0000-0000-000000000000", []),
            "get_address_job_result": ("job-tracker/result/00000000-0000-0000-0000-000000000000", []),
        }
        for name, (endpoint, values) in cases.items():
            with self.subTest(name=name):
                args = self.request(name, "GET", endpoint)
                self.assertIn("--get", args)
                encoded = [args[i + 1] for i, flag in enumerate(args) if flag == "--data-urlencode"]
                self.assertEqual(encoded, ["api_key=11111111111111111111111111111111"] + values)
                self.assertNotIn("--data-binary", args)
                self.assertNotIn("-d", args)

    def test_post_search_requests(self):
        cases = {
            "search_addresses": ("index/all", {"fields": ["address_id", "address_1"],
                "filter": {"query": "Main Street", "display": "all"}, "offset": 0, "limit": 10}),
            "search_addresses_paginated": ("index/pagination", {"fields": ["address_id", "address_1"],
                "filter": {"query": "Main Street", "display": "all"}, "page": 1, "per_page": 10}),
            "search_address_clusters": ("index/clustering", {"clustering": {"precision": 5},
                "filter": {"query": "Main Street", "display": "all"}}),
            "find_addresses": ("show", {"address_ids": [4623361, 6281217]}),
        }
        for name, (endpoint, expected) in cases.items():
            with self.subTest(name=name):
                args = self.request(name, "POST", endpoint)
                self.assertIn("Content-Type: application/json", args)
                payload_arg = args[args.index("--data-binary") + 1]
                self.assertTrue(payload_arg.startswith("@"))
                payload = Path(payload_arg[1:])
                expected_path = (ROOT / self.script(name)).parent / (name + "_data.json")
                self.assertEqual(payload.resolve(), expected_path.resolve())
                self.assertEqual(json.loads(payload.read_text(encoding="utf-8")), expected)
                self.assertEqual(self.query(args), {"api_key": ["11111111111111111111111111111111"]})

    def script(self, name):
        return "API_5/" + ("Windows" if WINDOWS else "Linux") + "/AddressBook/" + name + (
            ".bat" if WINDOWS else ".sh")

    def request(self, name, method, endpoint):
        args, = self.capture(self.script(name))
        self.assertEqual(args[args.index("-X") + 1], method)
        self.assertIn("Accept: application/json", args)
        self.assertNotIn("-k", args)
        self.assertEqual(args[args.index("-o") + 1], name + "_RESPONSE.json")
        urls = [arg for arg in args if arg.startswith("https://")]
        self.assertEqual(len(urls), 1)
        self.assertEqual(urlsplit(urls[0]).netloc, "wh.route4me.com")
        self.assertEqual(urlsplit(urls[0]).path, "/modules/api/v5.0/address-book/addresses/" + endpoint)
        return args


if __name__ == "__main__":
    unittest.main(defaultTest=["AddressBookV5Read.test_get_requests",
                              "AddressBookV5Read.test_post_search_requests"])
