"""Offline request-contract coverage for Linux and Windows customer examples."""

import json
from pathlib import Path
import tempfile
import unittest
from urllib.parse import urlsplit

import test_example_requests as examples


class CustomerExamples(unittest.TestCase):
    capture = examples.ExampleRequests.capture
    query = examples.ExampleRequests.query

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        examples.install_stubs(cls.stubs)

    def test_customer_operations(self):
        platform = "Windows" if examples.WINDOWS else "Linux"
        extension = "bat" if examples.WINDOWS else "sh"
        for operation, method in (("create", "POST"), ("get", "GET"),
                                  ("update", "PUT"), ("delete", "DELETE")):
            with self.subTest(operation=operation):
                args, = self.capture(f"API_5/{platform}/Customers/{operation}_customer.{extension}")
                self.assertEqual(args[args.index("-X") + 1], method)
                self.assertEqual(self.query(args), {"api_key": ["1" * 32]})
                urls = [arg for arg in args if arg.startswith("https://")]
                self.assertEqual(len(urls), 1)
                url = urlsplit(urls[0])
                self.assertEqual(url.netloc, "wh.route4me.com")
                expected = "/modules/api/v5.0/customers"
                if operation != "create":
                    expected += "/" + "1" * 32
                self.assertEqual(url.path, expected)
                headers = [args[i + 1] for i, arg in enumerate(args) if arg == "-H"]
                self.assertIn("Accept: application/json", headers)
                if operation in ("create", "update"):
                    self.assertIn("Content-Type: application/json", headers)
                    data = args[args.index("-d") + 1]
                    self.assertTrue(data.startswith("@"))
                    path = Path(data[1:])
                    self.assertTrue(path.is_absolute())
                    payload = json.loads(path.read_text(encoding="utf-8"))
                    self.assertEqual(set(payload), {"name", "external_id", "status"})
                    self.assertTrue(payload["name"])
                    self.assertTrue(payload["external_id"])
                    self.assertEqual(payload["status"], 1)
                else:
                    self.assertNotIn("-d", args)


if __name__ == "__main__":
    unittest.main()
