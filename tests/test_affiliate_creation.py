"""Check the affiliate creation request without invoking a provider."""

from pathlib import Path
import tempfile
import unittest
from urllib.parse import urlsplit

import test_example_requests as requests


class AffiliateCreation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture

    def test_create_uses_affiliates_resource(self):
        script = ("Windows/Route4Me OA/User/User_affiliate_create.bat" if requests.WINDOWS
                  else "Linux/Route4Me OA/Affiliates/User_affiliate_create.sh")
        args, = self.capture(script)
        urls = [arg for arg in args if arg.startswith("https://")]
        self.assertEqual(len(urls), 1)
        url = urlsplit(urls[0])
        self.assertEqual(url.netloc, "oa.route4me.com")
        self.assertEqual(url.path, "/api/v1/user/affiliates")
        self.assertEqual(args[args.index("-X") + 1], "POST")
        self.assertEqual(args[args.index("-d") + 1], "@User_affiliate_create_data.json")
        self.assertIn("Content-Type: application/json", args)
        self.assertIn("Accept: application/json", args)


if __name__ == "__main__":
    unittest.main()
