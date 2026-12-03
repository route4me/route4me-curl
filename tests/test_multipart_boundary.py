"""Reproduce multipart header behavior against a hosted-runner loopback server.

No example script, provider URL, account credential or external API is used.
"""

from email import policy
from email.parser import BytesParser
from http.server import BaseHTTPRequestHandler, HTTPServer
import queue
import shutil
import subprocess
import threading
import unittest


class MultipartBoundary(unittest.TestCase):
    def test_explicit_multipart_header_keeps_generated_boundary(self):
        captured = queue.Queue()

        class Capture(BaseHTTPRequestHandler):
            def do_POST(self):
                body = self.rfile.read(int(self.headers["Content-Length"]))
                captured.put((self.headers.get_all("Content-Type"), body))
                self.send_response(200)
                self.end_headers()

            def log_message(self, *args):
                pass

        curl = shutil.which("curl.exe") or shutil.which("curl")
        self.assertIsNotNone(curl, "curl is required for the wire-level regression")
        subprocess.run([curl, "--version"], check=True)
        server = HTTPServer(("127.0.0.1", 0), Capture)
        worker = threading.Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            for header in (None, "multipart/form-data", "multipart/form-data;"):
                with self.subTest(header=header):
                    command = [curl, "--silent", "--show-error", "--fail",
                               "--noproxy", "*", "--proto", "=http", "--max-time", "5",
                               "--form", "member=offline-example",
                               "--form", "message=Example with spaces",
                               "http://127.0.0.1:" + str(server.server_port) + "/"]
                    if header is not None:
                        command.extend(["--header", "Content-Type: " + header])
                    subprocess.run(command, check=True, timeout=10)
                    headers, body = captured.get(timeout=2)
                    self.assertEqual(len(headers), 1)
                    message = BytesParser(policy=policy.default).parsebytes(
                        ("Content-Type: " + headers[0] + "\r\nMIME-Version: 1.0\r\n\r\n").encode()
                        + body)
                    self.assertEqual(message.get_content_type(), "multipart/form-data")
                    boundary = message.get_boundary()
                    self.assertTrue(boundary, "curl must supply a multipart boundary")
                    self.assertTrue(body.startswith(b"--" + boundary.encode() + b"\r\n"))
                    self.assertIn(b"--" + boundary.encode() + b"--", body)
                    fields = {part.get_param("name", header="Content-Disposition"):
                              part.get_payload(decode=True).decode()
                              for part in message.iter_parts()}
                    self.assertEqual(fields, {"member": "offline-example",
                                              "message": "Example with spaces"})
        finally:
            server.shutdown()
            server.server_close()
            worker.join(timeout=2)


if __name__ == "__main__":
    unittest.main()
