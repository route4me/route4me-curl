"""Capture legacy route actions without deleting destinations or changing status."""

import unittest
from urllib.parse import urlsplit

from test_example_requests import ExampleRequests, WINDOWS


class LegacyRouteActions(ExampleRequests):
    def test_action_requests(self):
        platform = "Windows" if WINDOWS else "Linux"
        extension = ".bat" if WINDOWS else ".sh"
        cases = {
            "Route/delete_route_destinations_action": (
                "POST", "/actions/route/delete_route_destination.php", {"format": ["json"]}),
            "Addresses/mark_address_departed_legacy_get": (
                "GET", "/api/route/mark_address_departed.php",
                {"route_id": ["00000000000000000000000000000000"],
                 "address_id": ["123456789"], "is_departed": ["1"]}),
        }
        for name, (method, path, query) in cases.items():
            with self.subTest(name=name):
                args, = self.capture(platform + "/" + name + extension)
                self.assertEqual(args[args.index("-X") + 1], method)
                self.assertIn("Accept: application/json", args)
                self.assertNotIn("-k", args)
                url, = [arg for arg in args if arg.startswith("https://")]
                self.assertEqual(urlsplit(url).netloc, "api.route4me.com")
                self.assertEqual(urlsplit(url).path, path)
                self.assertEqual(self.query(args), {
                    "api_key": ["11111111111111111111111111111111"], **query})
                self.assertEqual(args[args.index("-o") + 1], name.split("/")[-1] + "_RESPONSE.json")
                self.assertNotIn("--data-binary", args)
                self.assertNotIn("-d", args)
                if method == "POST":
                    fields = [args[i + 1] for i, arg in enumerate(args) if arg == "-F"]
                    self.assertEqual(fields, ["route_destination_ids=123456789,234567890"])
                    self.assertFalse(any(arg.lower().startswith("content-type:") for arg in args))
                else:
                    self.assertNotIn("-F", args)


if __name__ == "__main__":
    unittest.main(defaultTest="LegacyRouteActions.test_action_requests")
