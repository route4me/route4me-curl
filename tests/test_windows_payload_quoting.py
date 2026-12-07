"""Check native Windows payload arguments using an offline curl replacement."""

from pathlib import Path
import shutil
import tempfile
import unittest
from urllib.parse import urlsplit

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
    capture_payload = requests.ExampleRequests.capture_payload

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

    def stage_customer_example(self, directory, include_payload=True):
        # Ampersand is both legal in Windows paths and a cmd.exe metacharacter.
        staged = Path(directory) / "客户 café & payload files"
        staged.mkdir()
        source = requests.ROOT / "API_5/Windows/Customers/create_customer.bat"
        fixture = source.with_name("create_customer_data.json")
        script = staged / source.name
        payload = staged / fixture.name
        shutil.copyfile(source, script)
        if include_payload:
            shutil.copyfile(fixture, payload)
        return script, payload, fixture.read_bytes()

    def assert_customer_request(self, calls, payload):
        args, = calls
        payload_flags = [i for i, arg in enumerate(args) if arg in ("-d", "--data-binary")]
        self.assertEqual(len(payload_flags), 1)
        expected = "@" + str(payload)
        self.assertEqual(args[payload_flags[0] + 1], expected)
        self.assertEqual([arg for arg in args if arg.startswith("@")], [expected])
        self.assertEqual(args[args.index("-X") + 1], "POST")
        url, = [arg for arg in args if arg.startswith("https://")]
        self.assertEqual(urlsplit(url).netloc, "wh.route4me.com")
        self.assertEqual(urlsplit(url).path, "/modules/api/v5.0/customers")

    def test_staged_payload_path_and_original_bytes(self):
        with tempfile.TemporaryDirectory(prefix="curl staged example ") as directory:
            script, payload, original = self.stage_customer_example(directory)
            # The shared harness launches native cmd.exe from a separate cwd.
            status, calls, forwarded = self.capture_payload(script)
            self.assertEqual(status, 0)
            self.assert_customer_request(calls, payload)
            self.assertEqual(forwarded, original)

    def test_staged_example_preserves_curl_failure_status(self):
        # Unlike Bash's errexit, this batch example explicitly returns errorlevel.
        # Missing files reach cURL (there is no script preflight); the shim returns 26.
        for name, include_payload, curl_status, expected_status in (
            ("missing payload", False, 0, 26),
            ("nonzero curl result", True, 23, 23),
        ):
            with self.subTest(case=name), tempfile.TemporaryDirectory(prefix="curl staged example ") as directory:
                script, payload, original = self.stage_customer_example(directory, include_payload)
                status, calls, forwarded = self.capture_payload(script, curl_exit_code=curl_status)
                self.assertEqual(status, expected_status)
                self.assert_customer_request(calls, payload)
                self.assertEqual(forwarded, original if include_payload else None)


if __name__ == "__main__":
    unittest.main()
