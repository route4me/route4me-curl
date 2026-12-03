"""Offline coverage for v4 address-book listing and existing mutations."""

import json
import unittest
from urllib.parse import urlsplit

from test_example_requests import ExampleRequests, ROOT, WINDOWS


class AddressBookV4(ExampleRequests):
    def script(self, name):
        return ("Windows" if WINDOWS else "Linux") + "/Addressbook/" + name + (
            ".bat" if WINDOWS else ".sh")

    def request(self, name, method, endpoint="address_book.php"):
        args, = self.capture(self.script(name))
        self.assertEqual(args[args.index("-X") + 1], method)
        urls = [arg for arg in args if arg.startswith(("http://", "https://"))]
        self.assertEqual(len(urls), 1)
        self.assertEqual(urlsplit(urls[0]).netloc, "api.route4me.com")
        self.assertEqual(urlsplit(urls[0]).path, "/api.v4/" + endpoint)
        self.assertEqual(self.query(args)["api_key"], ["11111111111111111111111111111111"])
        return args

    def payload(self, name, args):
        self.assertIn("Content-Type: application/json", args)
        value = args[args.index("-d") + 1]
        self.assertTrue(value.startswith("@"))
        path = (ROOT / self.script(name)).parent / value[1:]
        return json.loads(path.read_text(encoding="utf-8-sig"))

    def test_list_without_filters(self):
        args = self.request("Addressbook_get_contacts_without_filters", "GET")
        self.assertEqual(set(self.query(args)), {"api_key"})
        self.assertNotIn("-d", args)

    def test_list_with_pagination(self):
        args = self.request("Addressbook_get_contacts", "GET")
        self.assertEqual(self.query(args)["offset"], ["0"])
        self.assertEqual(self.query(args)["limit"], ["10"])

    def test_contact_with_pagination(self):
        args = self.request("Addressbook_get_contact_with_pagination", "GET")
        query = self.query(args)
        self.assertEqual(query["address_id"], ["4623361"])
        self.assertEqual(query["offset"], ["0"])
        self.assertEqual(query["limit"], ["10"])

    def test_existing_delete_contacts(self):
        name = "Addressbook_delete_contact"
        args = self.request(name, "DELETE")
        payload = self.payload(name, args)
        self.assertEqual(payload["address_ids"], [6879133])

    def test_existing_update_contact(self):
        name = "Addressbook_update_contact"
        args = self.request(name, "PUT")
        payload = self.payload(name, args)
        self.assertEqual(payload["address_id"], 6879135)
        self.assertEqual(payload["first_name"], "Modified")

    def test_existing_delete_group(self):
        name = "AddressBookGroup/remove_addressbook_group"
        args = self.request(name, "DELETE", "address_book_group.php")
        payload = self.payload(name, args)
        self.assertEqual(payload["group_id"], "F2F82052DF53763E2275C6D6BFBD7636")


if __name__ == "__main__":
    unittest.main(defaultTest=["AddressBookV4.test_list_without_filters",
                              "AddressBookV4.test_list_with_pagination",
                              "AddressBookV4.test_contact_with_pagination",
                              "AddressBookV4.test_existing_delete_contacts",
                              "AddressBookV4.test_existing_update_contact",
                              "AddressBookV4.test_existing_delete_group"])
