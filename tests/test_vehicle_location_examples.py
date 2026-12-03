"""Offline vehicle-location query coverage for Linux and native Windows."""

from pathlib import Path
import tempfile
import unittest
from urllib.parse import urlsplit

import test_example_requests as examples


class VehicleLocationExamples(unittest.TestCase):
    capture = examples.ExampleRequests.capture
    query = examples.ExampleRequests.query

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        examples.install_stubs(cls.stubs)

    def test_repeated_vehicle_ids_are_get_query_arguments(self):
        platform = "Windows" if examples.WINDOWS else "Linux"
        extension = "bat" if examples.WINDOWS else "sh"
        args, = self.capture(f"API_5/{platform}/Vehicles/get_vehicle_locations.{extension}")
        self.assertIn("--get", args)
        self.assertNotIn("-d", args)
        self.assertEqual(self.query(args), {"api_key": ["1" * 32]})
        filters = [args[i + 1] for i, arg in enumerate(args) if arg == "--data-urlencode"]
        self.assertEqual(filters, ["ids[]=" + "1" * 32, "ids[]=" + "2" * 32])
        urls = [arg for arg in args if arg.startswith("https://")]
        self.assertEqual(len(urls), 1)
        url = urlsplit(urls[0])
        self.assertEqual(url.netloc, "wh.route4me.com")
        self.assertEqual(url.path, "/modules/api/v5.0/vehicles/location")
        self.assertEqual(args[args.index("-o") + 1], "get_vehicle_locations_RESPONSE.json")


if __name__ == "__main__":
    unittest.main()
