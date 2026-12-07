"""Capture example requests with a local curl replacement on hosted runners."""

import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

import test_example_requests as requests


class RouteExport(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.stubs = Path(cls.temp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture
    capture_diagnostics = requests.ExampleRequests.capture_diagnostics
    query = requests.ExampleRequests.query

    def run_example(self, folder, name):
        platform, suffix = ("Windows", ".bat") if requests.WINDOWS else ("Linux", ".sh")
        argv, = self.capture(f"API_5/{platform}/{folder}/{name}{suffix}")
        url, = [arg for arg in argv if arg.startswith("https://")]
        return argv, urlsplit(url)

    def test_form_export_with_optional_column(self):
        for column in ("", "Route_ID"):
            with self.subTest(column=column), patch.dict(
                os.environ, ROUTE4ME_API_KEY="offline-key", ROUTE4ME_ROUTE_ID="A" * 32,
                ROUTE4ME_EXPORT_COLUMN=column,
            ):
                argv, url = self.run_example("Routes", "export_route")
                self.assertEqual(url.netloc, "wh.route4me.com")
                self.assertEqual(url.path, "/modules/api/v5.0/route-export/" + "A" * 32 + "/export")
                self.assertEqual(self.query(argv), {"api_key": ["offline-key"]})
                self.assertEqual(argv[argv.index("--request") + 1], "POST")
                self.assertEqual(argv[argv.index("--output") + 1], "exported_route.csv")
                self.assertIn("--silent", argv)
                self.assertIn("--show-error", argv)
                self.assertNotIn("--verbose", argv)
                self.assertNotIn("-v", argv)
                fields = [argv[i + 1] for i, flag in enumerate(argv) if flag == "--data-urlencode"]
                self.assertEqual(fields, ["format=csv", "all_custom_fields=True"] +
                                 (["columns=" + column] if column else []))

    def test_required_inputs_fail_on_stderr_without_exposing_values(self):
        platform, suffix = ("Windows", ".bat") if requests.WINDOWS else ("Linux", ".sh")
        script = f"API_5/{platform}/Routes/export_route{suffix}"
        values = {"ROUTE4ME_API_KEY": "offline-export-key", "ROUTE4ME_ROUTE_ID": "A" * 32}
        for missing in values:
            with self.subTest(missing=missing), patch.dict(os.environ, values):
                del os.environ[missing]
                result, calls = self.capture_diagnostics(script)
                self.assertEqual(result.returncode, 1)
                self.assertEqual(calls, [])
                self.assertEqual(result.stdout, b"")
                self.assertIn(f"Set {missing}".encode(), result.stderr)
                for value in values.values():
                    self.assertNotIn(value.encode(), result.stderr)


if __name__ == "__main__":
    unittest.main()
