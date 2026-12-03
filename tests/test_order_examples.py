"""Offline order example coverage, including pre-existing v4 filtering."""

import json
from pathlib import Path
import tempfile
import unittest

import test_example_requests as requests


class OrderExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="order stubs ")
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture

    def source(self, name, v5=True):
        return ("API_5/" if v5 else "") + ("Windows" if requests.WINDOWS else "Linux") + (
            "/Orders/" + name + (".bat" if requests.WINDOWS else ".sh"))

    def test_new_order_requests(self):
        base = "https://wh.route4me.com/modules/api/v5.0/"
        field_id = "/00000000-0000-0000-0000-000000000000"
        cases = [
            ("get_archived_orders", "POST", "orders/archive", {"per_page": 10, "cursor": "", "filters": {}}),
            ("search_orders", "POST", "orders-platform", {
                "order_ids": ["00000000-0000-0000-0000-000000000000"], "limit": 10, "offset": 0}),
            ("update_order_custom_field", "PUT", "orders-platform/order-custom-user-fields" + field_id,
             {"order_custom_field_label": "Example order field label"}),
            ("delete_order_custom_field", "DELETE", "orders-platform/order-custom-user-fields" + field_id, None),
            ("get_order_groups", "POST", "orders/aggregation/combined", {
                "filters": {"scheduled_for_range": ["2026-01-01", "2026-01-31"], "statuses": [15]}}),
        ]
        for name, method, path, expected in cases:
            with self.subTest(name=name):
                source = self.source(name)
                args, = self.capture(source)
                self.assertEqual(args[args.index("-X") + 1], method)
                self.assertIn(base + path + "?api_key=" + "1" * 32, args)
                if expected is None:
                    self.assertNotIn("--data-binary", args)
                    continue
                self.assertIn("Content-Type: application/json", args)
                payload_arg = args[args.index("--data-binary") + 1]
                self.assertTrue(payload_arg.startswith("@"))
                payload_path = Path(payload_arg[1:])
                self.assertTrue(payload_path.is_absolute())
                self.assertEqual(payload_path.resolve(), (requests.ROOT / source).with_name(
                    name + "_data.json").resolve())
                self.assertEqual(json.loads(payload_path.read_text()), expected)

    def test_get_parameters(self):
        cases = [
            ("get_order_custom_fields", True,
             "https://wh.route4me.com/modules/api/v5.0/orders-platform/order-custom-user-fields", []),
            ("get_order_history", True,
             "https://wh.route4me.com/modules/api/v5.0/orders/history", ["order_id=1"]),
            ("get_orders_updates", False,
             "https://api.route4me.com/api.v4/orders/changes.php", ["last_known_ts=1767225600"]),
        ]
        for name, v5, url, parameters in cases:
            with self.subTest(name=name):
                args, = self.capture(self.source(name, v5))
                self.assertIn("--get", args)
                self.assertIn(url, args)
                self.assertNotIn("--data-binary", args)
                actual = [args[i + 1] for i, arg in enumerate(args) if arg == "--data-urlencode"]
                self.assertCountEqual(actual, ["api_key=" + "1" * 32] + parameters)

    def test_existing_v4_filter_example(self):
        source = self.source("get_orders_by_scheduled_date", False)
        args, = self.capture(source)
        self.assertEqual(args[args.index("-X") + 1], "POST")
        self.assertIn("https://api.route4me.com/api.v4/order.php?api_key=" + "1" * 32, args)
        payload_arg = args[args.index("-d") + 1]
        self.assertEqual(payload_arg, "@get_orders_by_scheduled_date_data.json")
        payload = json.loads((requests.ROOT / source).with_name(payload_arg[1:]).read_text())
        self.assertEqual(payload["filter"]["display"], "all")
        self.assertEqual(payload["filter"]["limit"], 10)
        self.assertEqual(payload["filter"]["scheduled_for_YYMMDD"], ["2019-06-01", "2019-06-18"])


if __name__ == "__main__":
    unittest.main()
