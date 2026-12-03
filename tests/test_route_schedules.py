"""Capture recurring-route and calendar requests without modifying schedules."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from urllib.parse import urlsplit

from test_example_requests import ExampleRequests, ROOT, WINDOWS


class RouteSchedules(ExampleRequests):
    route_id = "00000000000000000000000000000000"

    @unittest.skipIf(WINDOWS, "Bash filename-only invocation")
    def test_payloads_when_invoked_by_basename(self):
        for name in ("update_schedule", "update_route_schedule"):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                script = ROOT / "API_5/Linux/RouteSchedules" / (name + ".sh")
                record = Path(tmp) / "arguments"
                env = {**os.environ, "CURL_ARGV_RECORD": str(record), "PATH": str(self.stubs)}
                subprocess.run([shutil.which("bash"), "-eu", script.name],
                               cwd=script.parent, env=env, stdout=subprocess.DEVNULL,
                               stderr=subprocess.DEVNULL, timeout=15, check=True)
                args, = [json.loads(line) for line in record.read_text(encoding="utf-8").splitlines()]
                body = args[args.index("--data-binary") + 1]
                self.assertTrue(body.startswith("@"))
                payload_path = (script.parent / body[1:]).resolve()
                self.assertEqual(payload_path, (script.parent / (name + "_data.json")).resolve())
                self.assertIsInstance(json.loads(payload_path.read_text(encoding="utf-8")), dict)

    def script(self, name):
        return "API_5/" + ("Windows" if WINDOWS else "Linux") + "/RouteSchedules/" + name + (
            ".bat" if WINDOWS else ".sh")

    def assert_request(self, args, method, path, response):
        self.assertEqual(args[args.index("-X") + 1], method)
        self.assertIn("Accept: application/json", args)
        self.assertNotIn("-k", args)
        urls = [arg for arg in args if arg.startswith("https://")]
        self.assertEqual(len(urls), 1)
        self.assertEqual(urlsplit(urls[0]).netloc, "wh.route4me.com")
        self.assertEqual(urlsplit(urls[0]).path, "/modules/api/v5.0/recurring-routes" + path)
        self.assertEqual(self.query(args), {"api_key": ["11111111111111111111111111111111"]})
        self.assertEqual(args[args.index("-o") + 1], response)

    def test_schedule_requests(self):
        cases = {
            "update_schedule": ("PUT", "/schedules/" + self.route_id),
            "update_route_schedule": ("PUT", "/route-schedules/" + self.route_id),
            "list_route_schedules": ("GET", "/route-schedules"),
            "delete_route_schedule": ("DELETE", "/route-schedules/" + self.route_id),
            "delete_route_schedule_items": ("DELETE", "/route-schedules/" + self.route_id + "/items"),
        }
        for name, (method, path) in cases.items():
            with self.subTest(name=name):
                script = self.script(name)
                args, = self.capture(script)
                self.assert_request(args, method, path, name + "_RESPONSE.json")
                if method == "PUT":
                    self.assertIn("Content-Type: application/json", args)
                    data = args[args.index("--data-binary") + 1]
                    self.assertTrue(data.startswith("@"))
                    payload_path = Path(data[1:])
                    self.assertEqual(payload_path.resolve(),
                                     ((ROOT / script).parent / (name + "_data.json")).resolve())
                    payload = json.loads(payload_path.read_text(encoding="utf-8"))
                    if name == "update_schedule":
                        self.assertEqual(set(payload), {"name", "schedule_blacklist", "schedule", "timezone"})
                        self.assertEqual(payload["name"], "Example daily schedule")
                        self.assertEqual(payload["schedule_blacklist"], [])
                        self.assertEqual(payload["timezone"], "America/New_York")
                        self.assertIsInstance(payload["schedule"], str)
                        self.assertEqual(json.loads(payload["schedule"]), {"enabled": False, "mode": "daily"})
                    else:
                        self.assertEqual(payload, {"schedule_uid": self.route_id,
                                                   "member_id": 1, "vehicle_id": self.route_id})
                else:
                    self.assertNotIn("--data-binary", args)
                    self.assertNotIn("-d", args)

    def test_multiple_route_deletions(self):
        calls = self.capture(self.script("delete_multiple_route_schedules"))
        self.assertEqual(len(calls), 2)
        for args, route_id in zip(calls, [self.route_id, "11111111111111111111111111111111"]):
            self.assert_request(args, "DELETE", "/route-schedules/" + route_id,
                                "delete_route_schedule_" + route_id + "_RESPONSE.json")
            self.assertNotIn("--data-binary", args)
            self.assertNotIn("-d", args)

    def test_existing_calendar(self):
        script = ("Windows/Route/get_schedule_calendar.bat" if WINDOWS
                  else "Linux/Route/get_schedule_calendar.sh")
        args, = self.capture(script)
        self.assertEqual(args[args.index("-X") + 1], "GET")
        url, = [arg for arg in args if arg.startswith("https://")]
        self.assertEqual(urlsplit(url).netloc, "api.route4me.com")
        self.assertEqual(urlsplit(url).path, "/api/schedule_calendar_data.php")
        self.assertEqual(self.query(args), {
            "api_key": ["11111111111111111111111111111111"],
            "date_from_string": ["2020-10-20"], "date_to_string": ["2020-11-20"],
            "timezone_offset_minutes": ["-240"], "orders": ["true"],
            "ab": ["true"], "routes_count": ["true"],
        })
        self.assertEqual(args[args.index("-o") + 1], "get_schedule_calendar_RESPONSE.json")


if __name__ == "__main__":
    unittest.main(defaultTest=["RouteSchedules.test_schedule_requests",
                               "RouteSchedules.test_multiple_route_deletions",
                               "RouteSchedules.test_existing_calendar",
                               "RouteSchedules.test_payloads_when_invoked_by_basename"])
