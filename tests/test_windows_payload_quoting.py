"""Check native Windows payload arguments using an offline curl replacement."""

from pathlib import Path
import tempfile
import unittest

import test_example_requests as requests


@unittest.skipUnless(requests.WINDOWS, "native cmd.exe examples")
class WindowsPayloadQuoting(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="curl payload stubs ")
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture

    def test_payload_file_arguments(self):
        examples = [
            "Linux/Territory/update_circle_zone",
            "Windows/Geocoding/bulk_geocoding",
            "Windows/Members/app_purchase_user_license",
            "Windows/Members/device_license_record",
            "Windows/Members/webinar_registration",
        ]
        for example in examples:
            with self.subTest(example=example):
                args, = self.capture(example + ".bat")
                payload = requests.ROOT / (example + "_data.json")
                self.assertIn("-d", args)
                self.assertEqual(args[args.index("-d") + 1], "@" + str(payload))
                self.assertTrue(payload.is_file())
                self.assertTrue(payload.read_bytes(), "The payload file must not be empty")


if __name__ == "__main__":
    unittest.main()
