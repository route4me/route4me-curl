"""Capture recurring-route examples without contacting the provider."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from urllib.parse import urlsplit

import test_example_requests as examples


class RecurringRouteExamples(unittest.TestCase):
    capture = examples.ExampleRequests.capture
    query = examples.ExampleRequests.query

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        examples.install_stubs(cls.stubs)

    def test_recurring_route_requests(self):
        platform = "Windows" if examples.WINDOWS else "Linux"
        extension = "bat" if examples.WINDOWS else "sh"
        route_id, schedule_id, vehicle_id = "1" * 32, "2" * 32, "3" * 32
        cases = (
            ("create_schedule", "POST", "schedules"),
            ("delete_schedule", "DELETE", f"schedules/{schedule_id}"),
            ("get_schedules", "GET", "schedules"),
            ("create_master_route", "POST", "master-routes"),
            ("create_route_schedule", "POST", "route-schedules"),
            ("get_route_schedule", "GET", f"route-schedules/{route_id}"),
            ("is_scheduled_route_copy", "GET", f"scheduled-routes/is-copy/{route_id}"),
            ("get_route_schedule_preview", "GET", f"route-schedules/{route_id}/preview"),
            ("get_schedule", "GET", f"schedules/{schedule_id}"),
            ("get_scheduled_routes_copies", "POST", "scheduled-routes/get-copies"),
            ("replace_route_schedule", "PUT", f"route-schedules/replace/{route_id}"),
        )
        schedule = {
            "name": "Every other day", "schedule_blacklist": [], "timezone": "UTC",
            "advance_interval": 1, "advance_schedule_interval_days": 0,
        }
        payloads = {
            "create_schedule": schedule,
            "create_master_route": {
                **schedule, "route_id": route_id, "route_name": "Recurring route",
                "member_id": 12345, "vehicle_id": vehicle_id,
            },
            "create_route_schedule": {"route_id": route_id, "schedule_uid": schedule_id},
            "get_scheduled_routes_copies": {
                "route_id": route_id, "schedule_id": schedule_id, "route_date": "2030-01-01",
            },
            "replace_route_schedule": {
                **schedule, "schedule_uid": schedule_id,
                "member_id": 12345, "vehicle_id": vehicle_id,
            },
        }
        for name, method, path in cases:
            with self.subTest(operation=name):
                args, = self.capture(f"API_5/{platform}/RecurringRoutes/{name}.{extension}")
                self.assertEqual(args[args.index("-X") + 1], method)
                self.assertEqual(args[args.index("-o") + 1], name + "_RESPONSE.json")
                query = {"api_key": ["1" * 32]}
                if name == "delete_schedule":
                    query["with_routes"] = ["false"]
                self.assertEqual(self.query(args), query)
                urls = [arg for arg in args if arg.startswith("https://")]
                self.assertEqual(len(urls), 1)
                url = urlsplit(urls[0])
                self.assertEqual(url.netloc, "wh.route4me.com")
                self.assertEqual(url.path, "/modules/api/v5.0/recurring-routes/" + path)
                filters = [args[i + 1] for i, arg in enumerate(args) if arg == "--data-urlencode"]
                if name == "get_route_schedule_preview":
                    self.assertIn("--get", args)
                    self.assertEqual(filters, ["start=2030-01-01", "end=2030-01-31"])
                else:
                    self.assertNotIn("--get", args)
                    self.assertEqual(filters, [])
                if name not in payloads:
                    self.assertNotIn("-d", args)
                    continue
                headers = [args[i + 1] for i, arg in enumerate(args) if arg == "-H"]
                self.assertIn("Content-Type: application/json", headers)
                data = args[args.index("-d") + 1]
                self.assertTrue(data.startswith("@"))
                data_path = Path(data[1:])
                self.assertTrue(data_path.is_absolute())
                payload = json.loads(data_path.read_text(encoding="utf-8"))
                if name in {"create_schedule", "create_master_route", "replace_route_schedule"}:
                    recurrence = payload.pop("schedule")
                    self.assertIsInstance(recurrence, str)
                    self.assertEqual(json.loads(recurrence), {
                        "enabled": True, "mode": "daily", "daily": {"every": 2},
                        "from": "2030-01-01", "timestamp": 1893456000,
                    })
                self.assertEqual(payload, payloads[name])


    @unittest.skipIf(examples.WINDOWS, "Bash example")
    def test_default_payload_when_launched_by_filename(self):
        folder = examples.ROOT / "API_5/Linux/RecurringRoutes"
        with tempfile.TemporaryDirectory() as directory:
            record = Path(directory) / "arguments.jsonl"
            env = {**os.environ, "CURL_ARGV_RECORD": str(record), "PATH": str(self.stubs)}
            subprocess.run([shutil.which("bash"), "-eu", "create_schedule.sh"],
                           cwd=folder, env=env, check=True, timeout=15)
            args = json.loads(record.read_text(encoding="utf-8"))
        self.assertEqual(args[args.index("-d") + 1],
                         "@" + str(folder / "create_schedule_data.json"))


if __name__ == "__main__":
    unittest.main()
