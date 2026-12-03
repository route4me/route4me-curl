"""Capture the Windows autocomplete request without contacting the API."""

from pathlib import Path
import tempfile
import unittest

import test_example_requests as request_examples


@unittest.skipUnless(request_examples.WINDOWS, "cmd.exe example")
class AutocompleteRequest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        request_examples.install_stubs(cls.stubs)

    capture = request_examples.ExampleRequests.capture
    query = request_examples.ExampleRequests.query

    def test_address_is_encoded_by_curl(self):
        args, = self.capture("Windows/Other/autocomplete_address.bat")
        self.assertIn("--get", args)
        values = [args[i + 1] for i, flag in enumerate(args)
                  if flag == "--data-urlencode"]
        self.assertEqual(values, ["address=10700 Heatherwood Dr Spotsylvania"])
        query = self.query(args)
        self.assertEqual(query["include_ab"], ["true"])
        self.assertEqual(query["include_orders"], ["false"])
        self.assertEqual(query["api_key"], ["1" * 32])
        self.assertNotIn("address", query)


if __name__ == "__main__":
    unittest.main()
