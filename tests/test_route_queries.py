"""Capture route listing and custom-data requests without network calls."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from urllib.parse import urlsplit

from test_example_requests import ExampleRequests, ROOT, WINDOWS


class RouteQueries(ExampleRequests):
    @unittest.skipIf(WINDOWS, "Bash filename-only invocation")
    def test_payloads_when_invoked_by_basename(self):
        for name in ("list_routes", "get_route_datatable", "get_bulk_route_custom_data"):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                script = ROOT / "API_5/Linux/Routes" / (name + ".sh")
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

    def test_query_requests(self):
        cases = {
            "list_routes": ("POST", "", {"limit": ["10"], "offset": ["0"]}),
            "list_routes_paginated": ("GET", "/paginate", {"page": ["1"], "per_page": ["10"]}),
            "list_routes_fallback_paginated": (
                "GET", "/fallback/paginate", {"page": ["1"], "per_page": ["10"]}),
            "get_route_datatable": ("POST", "/datatable", {}),
            "get_route_datatable_config": ("GET", "/datatable/config", {}),
            "get_route_datatable_fallback_config": ("GET", "/fallback/datatable/config", {}),
            "get_bulk_route_custom_data": ("POST", "/custom-data/bulk", {}),
        }
        for name, (method, suffix, query) in cases.items():
            with self.subTest(name=name):
                script = "API_5/" + ("Windows" if WINDOWS else "Linux") + "/Routes/" + name + (
                    ".bat" if WINDOWS else ".sh")
                args, = self.capture(script)
                self.assertEqual(args[args.index("-X") + 1], method)
                self.assertIn("Accept: application/json", args)
                self.assertNotIn("-k", args)
                url, = [arg for arg in args if arg.startswith("https://")]
                self.assertEqual(urlsplit(url).netloc, "wh.route4me.com")
                self.assertEqual(urlsplit(url).path, "/modules/api/v5.0/routes" + suffix)
                self.assertEqual(self.query(args), {
                    "api_key": ["11111111111111111111111111111111"], **query})
                self.assertEqual(args[args.index("-o") + 1], name + "_RESPONSE.json")
                if method == "GET":
                    self.assertNotIn("--data-binary", args)
                    self.assertNotIn("-d", args)
                    continue
                self.assertIn("Content-Type: application/json", args)
                body = args[args.index("--data-binary") + 1]
                self.assertTrue(body.startswith("@"))
                payload_path = Path(body[1:])
                self.assertEqual(payload_path.resolve(),
                                 ((ROOT / script).parent / (name + "_data.json")).resolve())
                payload = json.loads(payload_path.read_text(encoding="utf-8"))
                if name == "list_routes":
                    self.assertEqual(payload, {})
                elif name == "get_route_datatable":
                    self.assertEqual(payload, {"query": "Example route", "page": 1, "per_page": 10,
                                               "directions": False, "notes": False, "timezone": "UTC"})
                else:
                    self.assertEqual(payload, {"route_ids": ["00000000000000000000000000000000",
                                                            "11111111111111111111111111111111"]})


if __name__ == "__main__":
    unittest.main(defaultTest=["RouteQueries.test_query_requests",
                               "RouteQueries.test_payloads_when_invoked_by_basename"])
