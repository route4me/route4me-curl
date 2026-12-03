"""Offline captures of the official v5 telematics list-or-fetch GET."""

import base64
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

import test_example_requests as requests


class TelematicsV5Get(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="telematics-v5-get-")
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture

    def request(self, **configuration):
        platform = "Windows" if requests.WINDOWS else "Linux"
        suffix = ".bat" if requests.WINDOWS else ".sh"
        env = {"ROUTE4ME_API_KEY": "offline-key", "ROUTE4ME_PAGE": "",
               "ROUTE4ME_PER_PAGE": "", "ROUTE4ME_CONNECTION_TOKEN": "",
               **configuration}
        with patch.dict(os.environ, env):
            args, = self.capture(f"API_5/{platform}/Telematics/get_connections{suffix}")
        url, = [arg for arg in args if arg.startswith("https://")]
        parsed = urlsplit(url)
        self.assertEqual(parsed.netloc, "wh.route4me.com")
        self.assertEqual(parsed.path, "/modules/api/v5.0/telematics/connections")
        self.assertEqual(parsed.query, "")
        self.assertEqual(args[args.index("--request") + 1], "GET")
        self.assertIn("--get", args)
        self.assertIn("Accept: application/json", args)
        for body_flag in ("-d", "--data", "--data-binary", "-F", "--form"):
            self.assertNotIn(body_flag, args)
        return [args[i + 1] for i, arg in enumerate(args) if arg == "--data-urlencode"]

    def test_lists_with_api_key_and_default_pagination(self):
        self.assertEqual(self.request(), [
            "api_key=offline-key", "page=1", "per_page=10",
        ])

    def test_filters_by_token_and_encodes_reserved_characters(self):
        fields = self.request(ROUTE4ME_CONNECTION_TOKEN="token + / & ?#",
                              ROUTE4ME_PAGE="3", ROUTE4ME_PER_PAGE="100")
        self.assertEqual(fields, [
            "api_key=offline-key", "page=3", "per_page=100",
            "connection_token=token + / & ?#",
        ])

    @unittest.skipUnless(requests.WINDOWS, "Native Windows delayed expansion")
    def test_preserves_exclamation_marks_with_delayed_expansion_enabled(self):
        script = requests.ROOT / "API_5/Windows/Telematics/get_connections.bat"
        with tempfile.TemporaryDirectory() as tmp:
            record = Path(tmp) / "arguments"
            env = {**os.environ, "PATH": str(self.stubs), "CURL_ARGV_RECORD": str(record),
                   "ROUTE4ME_API_KEY": "offline-key", "ROUTE4ME_PAGE": "1",
                   "ROUTE4ME_PER_PAGE": "10", "ROUTE4ME_CONNECTION_TOKEN": "token!expansion!tail",
                   "expansion": "changed"}
            command = f'"{os.environ["COMSPEC"]}" /d /v:on /c call "{script}"'
            subprocess.run(command, cwd=tmp, env=env, check=True, timeout=15,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            line, = record.read_text(encoding="utf-8-sig").splitlines()
            args = [base64.b64decode(arg).decode("utf-8") for arg in line.split("\t")]
            fields = [args[i + 1] for i, arg in enumerate(args) if arg == "--data-urlencode"]
            self.assertIn("connection_token=token!expansion!tail", fields)


if __name__ == "__main__":
    unittest.main()
