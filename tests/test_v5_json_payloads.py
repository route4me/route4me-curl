"""Capture Windows V5 requests without invoking the real curl or an API."""

import json
from pathlib import Path
import tempfile
import unittest

import test_example_requests as requests


@unittest.skipUnless(requests.WINDOWS, "native cmd.exe examples")
class V5JsonPayloads(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="curl payload stubs ")
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture
    query = requests.ExampleRequests.query

    def test_file_payloads_from_an_unrelated_working_directory(self):
        cases = [
            ("Notes/add_notes_to_route", "POST", "/notes", "strNoteContents", "Test Note Content"),
            ("RouteDestinations/mark_address_as_visited", "PUT", "/route-destinations", "is_visited", True),
        ]
        for example, method, endpoint, field, expected in cases:
            with self.subTest(example=example):
                args, = self.capture("API_5/Windows/" + example + ".bat")
                self.assertEqual(args[args.index("-X") + 1], method)
                payload_arg = args[args.index("-d") + 1]
                self.assertTrue(payload_arg.startswith("@"))
                payload = Path(payload_arg[1:])
                self.assertTrue(payload.is_absolute())
                self.assertEqual(payload.resolve(),
                                 (requests.ROOT / ("API_5/Windows/" + example + "_data.json")).resolve())
                self.assertEqual(json.loads(payload.read_text())[field], expected)
                self.assertEqual(self.query(args), {"api_key": ["1" * 32]})
                self.assertIn("https://wh.route4me.com/modules/api/v5.0" + endpoint +
                              "?api_key=" + "1" * 32, args)
                headers = [args[i + 1].rstrip(";") for i, arg in enumerate(args) if arg == "-H"]
                self.assertIn("Content-Type: application/json", headers)


if __name__ == "__main__":
    unittest.main()
