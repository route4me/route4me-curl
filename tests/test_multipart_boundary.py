"""Check multipart bodies against a hosted-runner loopback server.

Native example commands are captured with a recording shim. Only allowlisted
arguments are replayed with real curl, exclusively to a fixed loopback address.
No provider request, account credential or external API is used.
"""

from contextlib import contextmanager
from email import policy
from email.parser import BytesParser
from http.server import BaseHTTPRequestHandler, HTTPServer
import os
from pathlib import Path
import queue
import shutil
import subprocess
import tempfile
import threading
import unittest
from unittest.mock import patch

import test_example_requests as requests


@contextmanager
def capture_server(response_body=b"", *, status=200):
    captured = queue.Queue()

    class Capture(BaseHTTPRequestHandler):
        def do_POST(self):
            self.connection.settimeout(5)
            body = self.rfile.read(int(self.headers["Content-Length"]))
            captured.put((self.path, self.headers.get_all("Content-Type"), body))
            self.send_response(status)
            self.send_header("Content-Length", str(len(response_body)))
            self.end_headers()
            if response_body:
                self.wfile.write(response_body)

        def log_message(self, *args):
            pass

    server = HTTPServer(("127.0.0.1", 0), Capture)
    worker = threading.Thread(target=server.serve_forever, daemon=True)
    worker.start()
    try:
        yield server, captured
    finally:
        server.shutdown()
        server.server_close()
        worker.join(timeout=2)


def offline_curl(curl):
    # -q must be the first option: ignore user curl configuration entirely.
    return [curl, "-q", "--proxy", "", "--noproxy", "*",
            "--proto", "=http", "--max-redirs", "0",
            "--connect-timeout", "2", "--max-time", "5"]


class MultipartBoundary(unittest.TestCase):
    capture = requests.ExampleRequests.capture

    def real_curl(self):
        curl = shutil.which("curl.exe") or shutil.which("curl")
        self.assertIsNotNone(curl, "curl is required for the wire-level regression")
        return curl

    def parse_multipart(self, headers, body):
        self.assertEqual(len(headers), 1)
        message = BytesParser(policy=policy.default).parsebytes(
            ("Content-Type: " + headers[0] + "\r\nMIME-Version: 1.0\r\n\r\n").encode()
            + body)
        self.assertEqual(message.get_content_type(), "multipart/form-data")
        self.assertTrue(message.is_multipart())
        boundary = message.get_boundary()
        self.assertTrue(boundary, "curl must supply a multipart boundary")
        self.assertTrue(body.startswith(b"--" + boundary.encode() + b"\r\n"))
        self.assertIn(b"--" + boundary.encode() + b"--", body)
        return message

    def test_explicit_multipart_header_keeps_generated_boundary(self):
        curl = self.real_curl()
        subprocess.run([curl, "-q", "--version"], check=True, timeout=10)
        with capture_server() as (server, captured):
            for header in (None, "multipart/form-data", "multipart/form-data;"):
                with self.subTest(header=header):
                    command = offline_curl(curl) + [
                        "--silent", "--show-error", "--fail",
                        "--form", "member=offline-example",
                        "--form", "message=Example with spaces",
                        "http://127.0.0.1:" + str(server.server_port) + "/"]
                    if header is not None:
                        command.extend(["--header", "Content-Type: " + header])
                    subprocess.run(command, check=True, timeout=10, stdin=subprocess.DEVNULL)
                    path, headers, body = captured.get(timeout=2)
                    self.assertEqual(path, "/")
                    message = self.parse_multipart(headers, body)
                    fields = {part.get_param("name", header="Content-Disposition"):
                              part.get_payload(decode=True).decode()
                              for part in message.iter_parts()}
                    self.assertEqual(fields, {"member": "offline-example",
                                              "message": "Example with spaces"})
                    self.assertTrue(captured.empty(), "one request per invocation")

    def test_native_file_upload_preserves_filename_and_bytes(self):
        curl = self.real_curl()
        platform, suffix = ("Windows", ".bat") if requests.WINDOWS else ("Linux", ".sh")
        # Exercise both newline forms, UTF-8 text and binary bytes without parsing
        # the input as an address file or making any claim about provider acceptance.
        original = b"address,city\r\n" + '"1 Café Street","東京"\n'.encode("utf-8") + b"\x00\xff\r\nend"
        with tempfile.TemporaryDirectory(prefix="multipart upload ") as directory:
            folder = Path(directory)
            self.stubs = folder / "stubs"
            self.stubs.mkdir()
            requests.install_stubs(self.stubs)
            upload_folder = folder / "café & payload"
            upload_folder.mkdir()
            upload = upload_folder / "addresses & sample.csv"
            upload.write_bytes(original)
            env = {"ROUTE4ME_API_KEY": "offline-key", "ROUTE4ME_UPLOAD_ID": "offline-id",
                   "ROUTE4ME_UPLOAD_FILE": str(upload)}
            with patch.dict(os.environ, env):
                argv, = self.capture(f"{platform}/File uploading/upload_file_for_geocoding{suffix}")

            # Fail closed before invoking real curl if the example gains any
            # unexpected option, extra URL, redirect, file or data source.
            expected_options = [
                "--fail", "--silent", "--show-error", "--request", "POST",
                "--header", "Accept: application/json", "--form", "strFilename=@" + str(upload)]
            path = "/actions/upload/csv-xls-geocode.php?api_key=offline-key&strUploadID=offline-id"
            self.assertEqual(argv, expected_options + ["https://api.route4me.com" + path])
            with capture_server() as (server, captured):
                # Never pass the captured provider URL to real curl.
                command = offline_curl(curl) + argv[:-1] + [
                    "http://127.0.0.1:" + str(server.server_port) + path]
                subprocess.run(command, check=True, timeout=10, stdin=subprocess.DEVNULL,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                actual_path, headers, body = captured.get(timeout=2)
                self.assertEqual(actual_path, path)
                message = self.parse_multipart(headers, body)
                parts = list(message.iter_parts())
                self.assertEqual(len(parts), 1)
                part = parts[0]
                self.assertEqual(part.get_content_disposition(), "form-data")
                self.assertEqual(part.get_param("name", header="Content-Disposition"), "strFilename")
                self.assertEqual(part.get_filename(), upload.name)
                self.assertEqual(part.get_payload(decode=True), original)
                self.assertTrue(captured.empty(), "one request per invocation")
            self.assertEqual(upload.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
