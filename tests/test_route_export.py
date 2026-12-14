"""Check route export arguments and output on hosted runners."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

import test_example_requests as requests
from test_multipart_boundary import capture_server, offline_curl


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

    def native_export_request(self, *, curl_exit_code=0):
        curl = shutil.which("curl.exe") or shutil.which("curl")
        self.assertIsNotNone(curl, "curl is required for the route export regression")
        route_id = "A" * 32
        platform, suffix = ("Windows", ".bat") if requests.WINDOWS else ("Linux", ".sh")
        with patch.dict(os.environ, ROUTE4ME_API_KEY="offline-key",
                        ROUTE4ME_ROUTE_ID=route_id, ROUTE4ME_EXPORT_COLUMN="Route_ID"):
            result, calls = self.capture_diagnostics(
                f"API_5/{platform}/Routes/export_route{suffix}", curl_exit_code=curl_exit_code,
            )
        self.assertEqual(result.returncode, curl_exit_code)
        argv, = calls

        path = f"/modules/api/v5.0/route-export/{route_id}/export?api_key=offline-key"
        # Allow only the expected export options before replaying the request on loopback.
        output_name = "exported_route.csv"
        self.assertEqual(argv, [
            "--fail", "--silent", "--show-error", "--request", "POST",
            "--output", output_name, "--data-urlencode", "format=csv",
            "--data-urlencode", "all_custom_fields=True", "--data-urlencode",
            "columns=Route_ID", "https://wh.route4me.com" + path,
        ])
        return offline_curl(curl) + argv[:-1], path, output_name

    def test_native_export_writes_exact_response_bytes(self):
        command, path, output_name = self.native_export_request()
        for row_count in (1, 2048):
            with self.subTest(row_count=row_count), tempfile.TemporaryDirectory() as directory:
                response = b"Route_ID,Name\r\n" + "test-route,Café 東京\r\n".encode("utf-8") * row_count
                with capture_server(response) as (server, captured):
                    local_url = f"http://127.0.0.1:{server.server_port}{path}"
                    result = subprocess.run(
                        command + [local_url],
                        cwd=directory, check=True, timeout=10, stdin=subprocess.DEVNULL,
                        capture_output=True,
                    )
                    actual_path, _, body = captured.get(timeout=2)
                    self.assertEqual(actual_path, path)
                    self.assertEqual(parse_qs(body.decode("ascii"), strict_parsing=True), {
                        "format": ["csv"], "all_custom_fields": ["True"], "columns": ["Route_ID"],
                    })
                    self.assertTrue(captured.empty(), "one request per export")
                self.assertEqual((Path(directory) / output_name).read_bytes(), response)
                self.assertEqual(result.stdout, b"")
                self.assertEqual(result.stderr, b"")

    def test_failed_export_preserves_existing_output_and_creates_no_files(self):
        command, path, output_name = self.native_export_request(curl_exit_code=22)
        previous_export = b"Route_ID,Name\r\nprevious-route,Previous name\r\n"
        for has_previous_export in (False, True):
            with (
                self.subTest(has_previous_export=has_previous_export),
                tempfile.TemporaryDirectory() as directory,
            ):
                output = Path(directory) / output_name
                if has_previous_export:
                    output.write_bytes(previous_export)
                with capture_server(b"synthetic export error", status=503) as (server, captured):
                    local_url = f"http://127.0.0.1:{server.server_port}{path}"
                    result = subprocess.run(
                        command + [local_url], cwd=directory, timeout=10,
                        stdin=subprocess.DEVNULL, capture_output=True,
                    )
                    actual_path, _, _ = captured.get(timeout=2)
                    self.assertEqual(actual_path, path)
                    self.assertTrue(captured.empty(), "one request per failed export")
                self.assertEqual(result.returncode, 22)
                self.assertEqual(result.stdout, b"")
                self.assertIn(b"503", result.stderr)
                self.assertCountEqual(Path(directory).iterdir(), [output] if has_previous_export else [])
                if has_previous_export:
                    self.assertEqual(output.read_bytes(), previous_export)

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
