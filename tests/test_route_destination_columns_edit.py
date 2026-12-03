"""Check destination column order updates with an offline cURL stub."""

import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

import test_example_requests as requests


class DestinationColumnsEdit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.stubs = Path(cls.temp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture
    query = requests.ExampleRequests.query

    def test_edit_keeps_column_order(self):
        os_folder, extension = ("Windows", ".bat") if requests.WINDOWS else ("Linux", ".sh")
        data = {"columns_configurator_key": "example-columns",
                "order": ["destination_alias", "route_destination_id"]}
        with tempfile.TemporaryDirectory() as folder, patch.dict(os.environ, ROUTE4ME_API_KEY="offline-key"):
            file = Path(folder) / "column order.json"
            file.write_text(json.dumps(data), encoding="utf-8")
            script = f"API_5/{os_folder}/RouteDestinations/edit_destination_columns{extension}"
            argv, = self.capture(script, str(file))
            url, = [argument for argument in argv if argument.startswith("https://")]
            self.assertEqual(urlsplit(url).netloc, "wh.route4me.com")
            self.assertEqual(urlsplit(url).path, "/modules/api/v5.0/route-destinations/columns")
            self.assertEqual(self.query(argv), {"api_key": ["offline-key"]})
            self.assertEqual(argv[argv.index("--request") + 1], "PUT")
            self.assertIn("Content-Type: application/json", argv)
            payload = argv[argv.index("--data-binary") + 1]
            self.assertEqual(payload, "@" + str(file))
            self.assertEqual(json.loads(Path(payload[1:]).read_text(encoding="utf-8")), data)


if __name__ == "__main__":
    unittest.main()
