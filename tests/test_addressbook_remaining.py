"""Offline request checks for comprehensive filters, saved geocoding and customers."""

import json
from pathlib import Path
import unittest
from urllib.parse import urlsplit

from test_example_requests import ExampleRequests, ROOT, WINDOWS


class RemainingAddressBook(ExampleRequests):
    def platform_script(self, folder, name):
        return folder.replace("{platform}", "Windows" if WINDOWS else "Linux") + "/" + name + (
            ".bat" if WINDOWS else ".sh")

    def test_comprehensive_filters(self):
        script = self.platform_script("{platform}/Addressbook", "Addressbook_get_contacts_with_filters")
        args, = self.capture(script)
        self.assertEqual(args[args.index("-X") + 1], "GET")
        self.assertIn("--get", args)
        urls = [arg for arg in args if arg.startswith("https://")]
        self.assertEqual(urls, ["https://api.route4me.com/api.v4/address_book.php"])
        values = [args[i + 1] for i, flag in enumerate(args) if flag == "--data-urlencode"]
        self.assertEqual(values, ["api_key=11111111111111111111111111111111",
            "address_id=4623361,6281217", "query=Main Street", "fields=address_id,address_1,first_name",
            "offset=0", "limit=10", "start=1609459200", "end=1640995200", "display=all"])

    def test_json_requests(self):
        cases = [
            ("{platform}/Addressbook", "save_geocoded_addresses", "api.route4me.com",
             "/api/address_book/save_geocoded.php", {"optimization_problem_id": "00000000000000000000000000000000"}),
            ("API_5/{platform}/Customers", "list_customers", "wh.route4me.com",
             "/modules/api/v5.0/customers/list", {"page": 1, "per_page": 10}),
        ]
        for folder, name, host, path, expected in cases:
            with self.subTest(name=name):
                script = self.platform_script(folder, name)
                args, = self.capture(script)
                self.assertEqual(args[args.index("-X") + 1], "POST")
                self.assertIn("Content-Type: application/json", args)
                self.assertIn("Accept: application/json", args)
                urls = [arg for arg in args if arg.startswith("https://")]
                self.assertEqual(len(urls), 1)
                self.assertEqual(urlsplit(urls[0]).netloc, host)
                self.assertEqual(urlsplit(urls[0]).path, path)
                self.assertEqual(self.query(args), {"api_key": ["11111111111111111111111111111111"]})
                body = args[args.index("--data-binary") + 1]
                self.assertTrue(body.startswith("@"))
                payload = Path(body[1:])
                self.assertEqual(payload.resolve(), ((ROOT / script).parent / (name + "_data.json")).resolve())
                self.assertEqual(json.loads(payload.read_text(encoding="utf-8")), expected)


if __name__ == "__main__":
    unittest.main(defaultTest=["RemainingAddressBook.test_comprehensive_filters",
                              "RemainingAddressBook.test_json_requests"])
