"""Capture example requests with a local curl replacement on hosted runners."""

import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

import test_example_requests as requests


class AdditionalOperations(unittest.TestCase):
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

    def test_explicit_request_bodies(self):
        cases = [
            ("Orders", "batch_create_orders", "POST", "orders-platform/batch-create",
             {"data": [{"address_1": "100 Example Street"}]}),
            ("Orders", "batch_delete_orders", "POST", "orders-platform/batch-delete",
             {"order_ids": ["example-order"]}),
            ("Orders", "batch_update_orders", "POST", "orders-platform/batch-update",
             {"order_ids": ["example-order"], "data": {"address_alias": "Warehouse"}}),
            ("Orders", "batch_update_orders_by_filter", "PUT", "orders-platform/batch-update/filter",
             {"data": {"address_alias": "Warehouse"}, "filters": {}}),
            ("Orders", "create_order_custom_field", "POST", "orders-platform/order-custom-user-fields",
             {"order_custom_field_name": "external_reference", "order_custom_field_label": "External reference"}),
            ("Orders", "assign_optimization_profile", "POST", "orders/aggregation/assign-optimization-profile",
             {"group_id": "example-group", "optimization_profile_id": "example-profile"}),
            ("TeamManagement", "add_driver_skills", "PATCH", "team/users/73",
             {"custom_data": {"driver_skills": "loading,oversize"}}),
            ("Facilities", "create_facility", "POST", "facilities",
             {"facility_alias": "Example warehouse", "address": "100 Example Street", "coordinates": {"lat": 39.96, "lng": -83.01}, "facility_types": [{"facility_type_id": 1, "is_default": True}], "status": 1}),
            ("LocationTypes", "create_location_type", "POST", "address-book/locations/types",
             {"name": "Example type"}),
            ("OptimizationProfiles", "create_optimization_profile", "POST", "optimization-profiles",
             {"profile_name": "Example profile"}),
        ]
        with tempfile.TemporaryDirectory() as directory, patch.dict(
            os.environ, ROUTE4ME_API_KEY="offline-key", ROUTE4ME_TEAM_USER_ID="73",
        ):
            file = Path(directory) / "operation payload.json"
            for folder, name, method, path, data in cases:
                with self.subTest(name=name):
                    file.write_text(json.dumps(data), encoding="utf-8")
                    argv, url = self.run_example(folder, name, str(file))
                    self.assertEqual(url.netloc, "wh.route4me.com")
                    self.assertEqual(url.path, "/modules/api/v5.0/" + path)
                    self.assertEqual(self.query(argv), {"api_key": ["offline-key"]})
                    self.assertEqual(argv[argv.index("--request") + 1], method)
                    self.assertIn("Content-Type: application/json", argv)
                    argument = argv[argv.index("--data-binary") + 1]
                    self.assertEqual(argument, "@" + str(file))
                    self.assertEqual(json.loads(Path(argument[1:]).read_text(encoding="utf-8")), data)


if __name__ == "__main__":
    unittest.main()
