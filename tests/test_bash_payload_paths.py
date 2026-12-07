"""Check default payload lookup from both supported Bash invocation locations."""

import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

import test_example_requests as requests


EXAMPLES = [
    "API_5/Linux/RouteBreaks/insert_break_after_elapsed_time.sh",
    "API_5/Linux/RouteBreaks/insert_break_after_locations.sh",
    "API_5/Linux/RouteBreaks/insert_break_after_service_time.sh",
    "API_5/Linux/RouteBreaks/insert_break_after_travel_time.sh",
    "API_5/Linux/AddressBarcodes/save_address_barcodes.sh",
    "API_5/Linux/Customers/create_customer.sh",
    "API_5/Linux/Customers/update_customer.sh",
    "API_5/Linux/Facilities/update_facility.sh",
    "API_5/Linux/LocationTypes/update_location_type.sh",
    "API_5/Linux/Locations/export_locations.sh",
    "API_5/Linux/Locations/get_locations_clustering.sh",
    "API_5/Linux/Locations/get_locations_combined.sh",
    "API_5/Linux/Locations/get_locations_export_columns.sh",
    "API_5/Linux/Locations/get_locations_heatmap.sh",
    "API_5/Linux/Locations/get_locations_list.sh",
    "API_5/Linux/Locations/get_locations_territories.sh",
    "API_5/Linux/OptimizationProfiles/delete_optimization_profile_entities.sh",
    "API_5/Linux/OptimizationProfiles/save_optimization_profile_entities.sh",
    "API_5/Linux/OptimizationProfiles/update_optimization_profile.sh",
    "API_5/Linux/Orders/get_archived_orders.sh",
    "API_5/Linux/Orders/get_order_groups.sh",
    "API_5/Linux/Orders/search_orders.sh",
    "API_5/Linux/Orders/update_order_custom_field.sh",
    "API_5/Linux/RouteStatus/set_planned_route_status.sh",
    "API_5/Linux/RouteStatus/update_route_status.sh",
    "Linux/File uploading/upload_geocoding_addresses.sh",
    "Linux/Optimizations/predict_optimization_time.sh",
    "Linux/Optimizations/update_optimization_destination.sh",
]


@unittest.skipIf(requests.WINDOWS, "Bash examples")
class BashPayloadPaths(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.stubs = Path(cls.temp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture
    capture_payload = requests.ExampleRequests.capture_payload

    def test_bundled_json_resolves_for_each_launch_location(self):
        with patch.dict(os.environ, ROUTE4ME_API_KEY="offline-key", ROUTE4ME_FACILITY_ID="sample-id"):
            for example in EXAMPLES:
                source = requests.ROOT / example
                filename = ("geocoding_addresses_data.json" if source.stem == "upload_geocoding_addresses"
                            else source.stem + "_data.json")
                with self.subTest(example=example), tempfile.TemporaryDirectory() as directory:
                    folder = Path(directory) / "example with spaces"
                    folder.mkdir()
                    script = folder / source.name
                    payload = folder / filename
                    shutil.copyfile(source, script)
                    shutil.copyfile(source.with_name(filename), payload)
                    for by_basename in (False, True):
                        with self.subTest(by_basename=by_basename):
                            args, = self.capture(script, by_basename=by_basename)
                            data, = [args[i + 1] for i, value in enumerate(args)
                                     if value in ("-d", "--data-binary")]
                            self.assertTrue(data.startswith("@"))
                            self.assertEqual(Path(data[1:]).resolve(), payload.resolve())
                            json.loads(payload.read_text(encoding="utf-8"))

    def test_staged_payload_bytes_and_curl_exit_status(self):
        source = requests.ROOT / "API_5/Linux/Customers/create_customer.sh"
        fixture = source.with_name("create_customer_data.json")
        original_bytes = fixture.read_bytes()
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory) / "example café & payload"
            folder.mkdir()
            script = folder / source.name
            payload = folder / fixture.name
            shutil.copyfile(source, script)

            # Bash uses the example's own shell options and exit status.
            for has_payload, curl_exit, expected_exit in [(True, 0, 0), (False, 0, 26), (True, 23, 23)]:
                with self.subTest(has_payload=has_payload, curl_exit=curl_exit):
                    if has_payload:
                        shutil.copyfile(fixture, payload)
                    else:
                        payload.unlink()
                    exit_code, calls, recorded_payload = self.capture_payload(script, curl_exit_code=curl_exit)
                    self.assertEqual(exit_code, expected_exit)
                    args, = calls
                    payload_args = [value for value in args if value.startswith("@")]
                    self.assertEqual(payload_args, ["@" + str(payload)])
                    self.assertEqual(args.count("-d"), 1)
                    self.assertEqual(args[args.index("-d") + 1], payload_args[0])
                    self.assertEqual(args[args.index("-X") + 1], "POST")
                    url, = [value for value in args if value.startswith("https://")]
                    self.assertEqual(urlsplit(url).path, "/modules/api/v5.0/customers")
                    self.assertEqual(recorded_payload, original_bytes if has_payload else None)


if __name__ == "__main__":
    unittest.main()
