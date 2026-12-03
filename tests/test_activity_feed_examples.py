"""Offline request coverage for the activity-feed example collection."""

import json
from pathlib import Path
import tempfile
import unittest

import test_example_requests as requests


class ActivityFeedExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture
    query = requests.ExampleRequests.query

    def example(self, name):
        return ("Windows" if requests.WINDOWS else "Linux") + "/Activities/" + name + (
            ".bat" if requests.WINDOWS else ".sh")

    def test_feed_reads(self):
        cases = [
            ("get_activity_feed", {"offset": "0", "limit": "20"}),
            ("get_activity_feed_by_type", {"activity_type": "insert-destination"}),
            ("get_activity_feed_by_route", {
                "route_id": "5C15E83A4BE005BCD1537955D28D51D7",
                "activity_type": "insert-destination"}),
        ]
        for name, filters in cases:
            with self.subTest(name=name):
                args, = self.capture(self.example(name))
                self.assertIn("--get", args)
                urls = [arg for arg in args if arg.startswith("https://")]
                self.assertEqual(urls, ["https://api.route4me.com/api.v4/activity_feed.php"])
                parameters = [args[i + 1] for i, arg in enumerate(args)
                              if arg == "--data-urlencode"]
                self.assertCountEqual(parameters, ["api_key=" + "1" * 32] +
                                      [key + "=" + value for key, value in filters.items()])
                self.assertNotIn("-d", args)

    def test_existing_custom_message_example(self):
        source = self.example("send_user_message")
        args, = self.capture(source)
        self.assertEqual(args[args.index("-X") + 1], "POST")
        self.assertIn("https://api.route4me.com/api.v4/activity_feed.php?api_key=" +
                      "1" * 32, args)
        self.assertIn("Content-Type: application/json", args)
        self.assertIn("-d@send_user_message_data.json", args)
        payload = json.loads((requests.ROOT / source).with_name(
            "send_user_message_data.json").read_text())
        self.assertEqual(payload["activity_type"], "user_message")
        self.assertEqual(payload["activity_message"], "Hello!")
        self.assertRegex(payload["route_id"], r"^[A-F0-9]{32}$")


if __name__ == "__main__":
    unittest.main()
