"""Capture example requests with a local curl replacement on hosted runners."""

import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

import test_example_requests as requests


class TeamAccountExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.stubs = Path(cls.temp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture
    query = requests.ExampleRequests.query

    def run_example(self, folder, name, *args):
        platform, suffix = ("Windows", ".bat") if requests.WINDOWS else ("Linux", ".sh")
        argv, = self.capture(f"API_5/{platform}/{folder}/{name}{suffix}", *args)
        url, = [arg for arg in argv if arg.startswith("https://")]
        return argv, urlsplit(url)

    def test_v5_team_and_account_operations(self):
        create = {"member_email": "driver@example.com", "member_type": "DRIVER"}
        update = {"preferred_units": "km"}
        cases = [
            ("get_account_profile", "GET", "profile-api", None),
            ("list_team_users", "GET", "team/users", None),
            ("get_team_user", "GET", "team/users/73", None),
            ("create_team_user", "POST", "team/users", create),
            ("update_team_user", "PATCH", "team/users/73", update),
            ("delete_team_user", "DELETE", "team/users/73", None),
            ("bulk_create_team_users", "POST", "team/users/bulk-insert", [create]),
        ]
        with tempfile.TemporaryDirectory() as directory, patch.dict(
            os.environ, ROUTE4ME_API_KEY="offline-key", ROUTE4ME_TEAM_USER_ID="73",
        ):
            file = Path(directory) / "team payload.json"
            for name, method, path, data in cases:
                with self.subTest(name=name):
                    args = ()
                    if data is not None:
                        file.write_text(json.dumps(data), encoding="utf-8")
                        args = (str(file),)
                    argv, url = self.run_example("TeamManagement", name, *args)
                    self.assertEqual(url.netloc, "wh.route4me.com")
                    self.assertEqual(url.path, "/modules/api/v5.0/" + path)
                    self.assertEqual(self.query(argv), {"api_key": ["offline-key"]})
                    self.assertEqual(argv[argv.index("--request") + 1], method)
                    if data is None:
                        self.assertNotIn("--data-binary", argv)
                        continue
                    self.assertIn("Content-Type: application/json", argv)
                    argument = argv[argv.index("--data-binary") + 1]
                    self.assertEqual(argument, "@" + str(file))
                    self.assertEqual(json.loads(Path(argument[1:]).read_text(encoding="utf-8")), data)

    def test_legacy_list_and_session(self):
        os_name, suffix = ("Windows", ".bat") if requests.WINDOWS else ("Linux", ".sh")
        cases = [
            ("list_member_users", "/api/member/view_users.php", ["limit=10", "offset=0"]),
            ("validate_member_session", "/datafeed/session/validate_session.php",
             ["format=json", "session_guid=offline+guid", "member_id=73"]),
        ]
        with patch.dict(os.environ, ROUTE4ME_API_KEY="offline-key",
                        ROUTE4ME_SESSION_GUID="offline+guid", ROUTE4ME_MEMBER_ID="73"):
            for name, expected_path, fields in cases:
                with self.subTest(name=name):
                    argv, = self.capture(f"{os_name}/Members/{name}{suffix}")
                    self.assertIn("--get", argv)
                    url, = [arg for arg in argv if arg.startswith("https://")]
                    self.assertEqual(urlsplit(url).netloc, "api.route4me.com")
                    self.assertEqual(urlsplit(url).path, expected_path)
                    query = [argv[i + 1] for i, flag in enumerate(argv) if flag == "--data-urlencode"]
                    self.assertEqual(query, ["api_key=offline-key", *fields])


    def test_legacy_member_write_variants(self):
        os_name, suffix = ("Windows", ".bat") if requests.WINDOWS else ("Linux", ".sh")
        cases = [
            ("edit_legacy_member", "PUT", {"member_id": 73, "member_phone": "+12025550123"}),
            ("delete_legacy_member", "DELETE", {"member_id": 73}),
        ]
        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, ROUTE4ME_API_KEY="offline-key"):
            file = Path(directory) / "member data.json"
            for name, method, data in cases:
                with self.subTest(name=name):
                    file.write_text(json.dumps(data), encoding="utf-8")
                    argv, = self.capture(f"{os_name}/Members/{name}{suffix}", str(file))
                    url, = [arg for arg in argv if arg.startswith("https://")]
                    self.assertEqual(urlsplit(url).netloc, "www.route4me.com")
                    self.assertEqual(urlsplit(url).path, "/api/member/view_users.php")
                    self.assertEqual(self.query(argv), {"api_key": ["offline-key"]})
                    self.assertEqual(argv[argv.index("--request") + 1], method)
                    self.assertIn("Content-Type: application/json", argv)
                    argument = argv[argv.index("--data-binary") + 1]
                    self.assertEqual(argument, "@" + str(file))
                    self.assertEqual(json.loads(Path(argument[1:]).read_text(encoding="utf-8")), data)


if __name__ == "__main__":
    unittest.main()
