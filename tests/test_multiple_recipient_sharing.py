"""Capture route sharing requests without sending email or calling the API."""

import unittest
from urllib.parse import urlsplit

from test_example_requests import ExampleRequests, WINDOWS


@unittest.skipUnless(WINDOWS, "Requires native cmd.exe")
class MultipleRecipientSharing(ExampleRequests):
    def test_each_recipient_uses_sharing_endpoint(self):
        calls = self.capture(
            "UseCase/ShareRouteMultipleRecipient/share_route_with_multiple_recipients.bat")
        self.assertEqual(len(calls), 2)
        recipients = ["recipient1@example.com", "recipient2@example.com"]
        for args, recipient in zip(calls, recipients):
            with self.subTest(recipient=recipient):
                self.assertEqual(args[args.index("-X") + 1], "POST")
                forms = [args[i + 1] for i, flag in enumerate(args) if flag == "-F"]
                self.assertEqual(forms, ["recipient_email=" + recipient])
                self.assertEqual(args[args.index("-o") + 1],
                                 "share_route_" + recipient + "_RESPONSE.json")
                urls = [arg for arg in args if arg.startswith("https://")]
                self.assertEqual(len(urls), 1)
                url = urlsplit(urls[0])
                self.assertEqual(url.netloc, "api.route4me.com")
                self.assertEqual(url.path, "/actions/route/share_route.php")
                query = self.query(args)
                self.assertEqual(query["route_id"], ["8EC394C7D9639F694314D87ADAD1EDC8"])
                self.assertEqual(query["response_format"], ["json"])
                self.assertNotIn("route_path_output", query)
                self.assertNotIn("-d", args)
                self.assertNotIn("--data", args)
                self.assertFalse(any("optimization" in arg for arg in args))


if __name__ == "__main__":
    unittest.main(defaultTest="MultipleRecipientSharing.test_each_recipient_uses_sharing_endpoint")
