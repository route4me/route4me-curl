"""Capture the token-based vendor GET without contacting Route4Me."""

import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import test_example_requests as requests


class VendorConnections(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.stubs = Path(cls.temp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture

    def test_token_is_url_encoded_in_get(self):
        folder, suffix = ("Windows", ".bat") if requests.WINDOWS else ("Linux", ".sh")
        with patch.dict(os.environ, ROUTE4ME_TELEMATICS_TOKEN="offline+test&token"):
            argv, = self.capture(f"{folder}/Telematics/get_vendor_connections{suffix}")
        self.assertIn("--get", argv)
        self.assertEqual(argv[argv.index("--data-urlencode") + 1], "api_token=offline+test&token")
        self.assertIn("https://telematics.route4me.com/api/vendors.php", argv)
        self.assertIn("Accept: application/json", argv)


if __name__ == "__main__":
    unittest.main()
