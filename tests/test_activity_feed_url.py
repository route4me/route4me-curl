"""Capture the activity-feed example in native cmd.exe without provider calls."""

import tempfile
import unittest
from pathlib import Path
from urllib.parse import urlsplit

import test_example_requests as examples


@unittest.skipUnless(examples.WINDOWS, "cmd.exe example")
class ActivityFeedURL(unittest.TestCase):
    capture = examples.ExampleRequests.capture
    query = examples.ExampleRequests.query

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        examples.install_stubs(cls.stubs)

    def test_activity_feed_url(self):
        args, = self.capture("API_5/Windows/ActivityFeed/get_activities_all.bat")
        self.assertEqual(args[args.index("-X") + 1], "GET")
        self.assertEqual(args[args.index("-o") + 1], "get_activities_all_RESPONSE.json")
        urls = [arg for arg in args if arg.startswith(("https://", "http://"))]
        self.assertEqual(len(urls), 1)
        url = urlsplit(urls[0])
        self.assertEqual(url.scheme, "https")
        self.assertEqual(url.netloc, "wh.route4me.com")
        self.assertEqual(url.path, "/modules/api/v5.0/activity/feed")
        self.assertEqual(self.query(args), {
            "api_key": ["1" * 32],
            "offset": ["0"],
            "limit": ["40"],
        })


if __name__ == "__main__":
    unittest.main()
