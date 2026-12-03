"""Offline request and payload checks for address barcode examples."""

import json
from pathlib import Path
import tempfile
import unittest

import test_example_requests as requests


class AddressBarcodeExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="barcode stubs ")
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture
    query = requests.ExampleRequests.query

    def example(self, name):
        return "API_5/" + ("Windows" if requests.WINDOWS else "Linux") + "/AddressBarcodes/" + name + (
            ".bat" if requests.WINDOWS else ".sh")

    def test_first_page_query(self):
        args, = self.capture(self.example("get_address_barcodes"))
        self.assertIn("--get", args)
        self.assertIn("https://wh.route4me.com/modules/api/v5.0/address-barcodes", args)
        parameters = [args[i + 1] for i, arg in enumerate(args) if arg == "--data-urlencode"]
        self.assertCountEqual(parameters, ["api_key=" + "1" * 32, "route_id=" + "0" * 32,
                                          "route_destination_id=1", "limit=10"])
        self.assertNotIn("--data-binary", args)

    def test_save_payload_from_an_unrelated_working_directory(self):
        source = self.example("save_address_barcodes")
        args, = self.capture(source)
        self.assertEqual(args[args.index("-X") + 1], "POST")
        self.assertEqual(self.query(args), {"api_key": ["1" * 32]})
        self.assertIn("https://wh.route4me.com/modules/api/v5.0/address-barcodes?api_key=" +
                      "1" * 32, args)
        self.assertIn("Content-Type: application/json", args)
        payload_arg = args[args.index("--data-binary") + 1]
        self.assertTrue(payload_arg.startswith("@"))
        payload_path = Path(payload_arg[1:])
        self.assertEqual(payload_path.resolve(), (requests.ROOT / source).with_name(
            "save_address_barcodes_data.json").resolve())
        self.assertTrue(payload_path.is_absolute())
        payload = json.loads(payload_path.read_text())
        self.assertEqual(payload["route_id"], "0" * 32)
        self.assertEqual(payload["route_destination_id"], 1)
        self.assertEqual(payload["barcodes"], [{
            "barcode": "example-package-001", "lat": 40.7128, "lng": -74.006,
            "timestamp_date": 1767225600, "timestamp_utc": 1767225600,
            "scanned_at": "2026-01-01 00:00:00", "scan_type": "QR-code"}])
        counterpart = requests.ROOT / "API_5" / ("Linux" if requests.WINDOWS else "Windows") / (
            "AddressBarcodes/save_address_barcodes_data.json")
        self.assertEqual(payload, json.loads(counterpart.read_text()))


if __name__ == "__main__":
    unittest.main()
