"""Capture the additional legacy and v5 route requests offline."""

import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

import test_example_requests as requests


class RouteOperationVariants(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.stubs = Path(cls.temp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture
    query = requests.ExampleRequests.query

    def test_route_operations(self):
        os_folder, extension = ("Windows", ".bat") if requests.WINDOWS else ("Linux", ".sh")
        route = "A" * 32
        env = {"ROUTE4ME_API_KEY": "offline-key", "ROUTE4ME_ROUTE_ID": route,
               "ROUTE4ME_ROUTE_NAME": "West & Central", "ROUTE4ME_DESTINATION_ID": "42",
               "ROUTE4ME_MEMBER_ID": "73"}
        v4_ids = {"route_id": [route], "route_destination_id": ["42"]}
        cases = [
            (f"API_5/{os_folder}/Routes/lookup_route_for_new_destination",
             "wh.route4me.com", "POST", "/modules/api/v5.0/routes/lookup-for-new-destination", {},
             {"route_info_server": "v5", "lat": 39.96, "lng": -83.01,
              "insert_mode": "optimal_anywhere", "recommend_by": "duration"}),
            (f"{os_folder}/Route/rename_route", "api.route4me.com", "POST",
             "/actions/route/rename_route.php", {"format": ["json"]}, None),
            (f"{os_folder}/Route/remove_route_destination_by_id", "api.route4me.com", "DELETE",
             "/api.v4/route.php", {**v4_ids, "format": ["json"]}, None),
            (f"{os_folder}/Addresses/mark_address_visited_route_action", "api.route4me.com", "PUT",
             "/api/route/mark_address_visited.php",
             {"route_id": [route], "address_id": ["42"], "member_id": ["73"],
              "is_visited": ["true"], "format": ["json"]}, None),
            (f"{os_folder}/Addresses/mark_address_visited_and_departed", "api.route4me.com", "PUT",
             "/api.v4/address.php", v4_ids, {"is_visited": True, "is_departed": True}),
            (f"{os_folder}/Addresses/update_route_address_with_addresses", "api.route4me.com", "PUT",
             "/api.v4/address.php", v4_ids, {"addresses": [{"route_destination_id": 42}]}),
        ]
        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, env):
            file = Path(directory) / "route data.json"
            for script, host, method, path, query, data in cases:
                with self.subTest(script=script):
                    arguments = ()
                    if data is not None:
                        file.write_text(json.dumps(data), encoding="utf-8")
                        arguments = (str(file),)
                    argv, = self.capture(script + extension, *arguments)
                    url, = [arg for arg in argv if arg.startswith("https://")]
                    self.assertEqual(urlsplit(url).netloc, host)
                    self.assertEqual(urlsplit(url).path, path)
                    self.assertEqual(self.query(argv), {"api_key": ["offline-key"], **query})
                    self.assertEqual(argv[argv.index("--request") + 1], method)
                    if path.endswith("rename_route.php"):
                        fields = [argv[i + 1] for i, arg in enumerate(argv) if arg == "--data-urlencode"]
                        self.assertEqual(fields, ["route_name=West & Central", "route_id=" + route])
                    if data is None:
                        self.assertNotIn("--data-binary", argv)
                        continue
                    self.assertIn("Content-Type: application/json", argv)
                    arg = argv[argv.index("--data-binary") + 1]
                    self.assertEqual(arg, "@" + str(file))
                    self.assertEqual(json.loads(Path(arg[1:]).read_text(encoding="utf-8")), data)


if __name__ == "__main__":
    unittest.main()
