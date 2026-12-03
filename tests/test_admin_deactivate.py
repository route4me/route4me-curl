"""Offline regression for the admin activation/deactivation JSON request."""

import unittest
from urllib.parse import urlsplit

from test_example_requests import ExampleRequests, WINDOWS


@unittest.skipUnless(WINDOWS, "Requires native cmd.exe")
class AdminDeactivate(ExampleRequests):
    def test_json_content_type(self):
        args, = self.capture("Windows/Route4Me OA/User/User_admin_deactivate.bat")
        headers = [args[i + 1] for i, flag in enumerate(args) if flag in ("-H", "--header")]
        content_types = [header for header in headers
                         if header.lower().startswith("content-type:")]
        self.assertEqual(content_types, ["Content-Type: application/json"])
        self.assertIn("Accept: application/json", headers)
        self.assertEqual(args[args.index("-X") + 1], "PATCH")
        self.assertEqual(args[args.index("-d") + 1], "@User_admin_deactivate_data.json")
        self.assertEqual(args[args.index("-o") + 1], "User_admin_deactivate_RESPONSE.json")
        urls = [arg for arg in args if arg.startswith("https://")]
        self.assertEqual(len(urls), 1)
        url = urlsplit(urls[0])
        self.assertEqual(url.netloc, "oa.route4me.com")
        self.assertEqual(url.path, "/api/v1/user/admins/44444444444444444444444444444444")


if __name__ == "__main__":
    unittest.main(defaultTest="AdminDeactivate.test_json_content_type")
