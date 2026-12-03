"""Offline coverage for address-book searches and display filters."""

import json
import unittest
from urllib.parse import urlsplit

from test_example_requests import ExampleRequests, ROOT, WINDOWS


class AddressBookSearch(ExampleRequests):
    def script(self, name):
        return ("Windows" if WINDOWS else "Linux") + "/Addressbook/" + name + (
            ".bat" if WINDOWS else ".sh")

    def request(self, name):
        args, = self.capture(self.script(name))
        urls = [arg for arg in args if arg.startswith(("http://", "https://"))]
        self.assertEqual(len(urls), 1)
        self.assertEqual(urlsplit(urls[0]).netloc, "api.route4me.com")
        self.assertEqual(urlsplit(urls[0]).path, "/api.v4/address_book.php")
        return args

    def test_display_search(self):
        args = self.request("Addressbook_search_with_display")
        self.assertIn("--get", args)
        values = [args[i + 1] for i, flag in enumerate(args) if flag == "--data-urlencode"]
        self.assertEqual(values, ["api_key=11111111111111111111111111111111",
                                  "query=Main Street", "fields=first_name,address_email",
                                  "offset=0", "limit=20", "display=routed"])

    def test_existing_field_search(self):
        args = self.request("Addressbook_get_specified_field_contains_specified_text")
        self.assertEqual(args[args.index("-X") + 1], "GET")
        query = self.query(args)
        self.assertEqual(query["query"], ["David" if WINDOWS else "david"])
        self.assertEqual(query["fields"], ["first_name,address_email"])
        self.assertEqual(query["offset"], ["0"])
        self.assertEqual(query["limit"], ["20"])

    def test_existing_query_with_limit(self):
        args = self.request("Addressbook_get_any_field_contains_specific_text")
        self.assertEqual(args[args.index("-X") + 1], "GET")
        query = self.query(args)
        self.assertEqual(query["query"], ["technology"])
        self.assertEqual(query["limit"], ["20"])

    def test_existing_group_filter(self):
        name = "AddressBookGroup/search_addressbook_group"
        args = self.request(name)
        self.assertIn("-XPOST", args)
        self.assertIn("Content-Type: application/json", args)
        payload_arg = args[args.index("-d") + 1]
        self.assertEqual(payload_arg, "@search_addressbook_group_data.json")
        payload_path = (ROOT / self.script(name)).parent / payload_arg[1:]
        payload = json.loads(payload_path.read_text(encoding="utf-8-sig"))
        self.assertEqual(payload["filter"], {"query": "Louisville", "display": "all"})
        self.assertEqual(payload["fields"], ["address_id", "address_1", "address_group"])
        self.assertEqual(payload["offset"], 0)
        self.assertEqual(payload["limit"], 10)


if __name__ == "__main__":
    unittest.main(defaultTest=["AddressBookSearch.test_display_search",
                              "AddressBookSearch.test_existing_field_search",
                              "AddressBookSearch.test_existing_query_with_limit",
                              "AddressBookSearch.test_existing_group_filter"])
