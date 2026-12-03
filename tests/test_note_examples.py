"""Check each version 5 notes request without contacting the provider."""

import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

import test_example_requests as requests


class NoteExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.stubs = Path(cls.temp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture
    query = requests.ExampleRequests.query

    def test_note_requests(self):
        route = "A" * 32
        note = {"route_id": route, "address_id": 12345,
                "strNoteContents": "Sample delivery note", "device_type": "web"}
        cases = [
            ("create_note", "POST", "", note),
            ("bulk_create_notes", "POST", "/bulk-create", {"notes": [note], "device_type": "web"}),
            ("create_note_custom_type", "POST", "/custom-types",
             {"note_custom_type": "Delivery outcome", "note_custom_type_values": ["Delivered"],
              "note_custom_field_type": 1}),
            ("update_note", "POST", "/765", {"strNoteContents": "Updated sample"}),
            ("delete_note", "DELETE", "/765", None),
            ("get_note", "GET", "/765", None),
            ("get_note_custom_types", "GET", "/custom-types", None),
            ("get_notes_by_destination", "GET", "/destination/12345", None),
            ("get_notes_by_route", "GET", "/route/" + route, None),
        ]
        folder, extension = ("Windows", ".bat") if requests.WINDOWS else ("Linux", ".sh")
        environment = {"ROUTE4ME_API_KEY": "offline-key", "ROUTE4ME_NOTE_ID": "765",
                       "ROUTE4ME_ROUTE_ID": route, "ROUTE4ME_DESTINATION_ID": "12345"}
        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, environment):
            file = Path(directory) / "note request.json"
            for name, method, path, data in cases:
                with self.subTest(name=name):
                    script = f"API_5/{folder}/Notes/{name}{extension}"
                    arguments = []
                    if data is not None:
                        file.write_text(json.dumps(data), encoding="utf-8")
                        arguments.append(str(file))
                    argv, = self.capture(script, *arguments)
                    url, = [arg for arg in argv if arg.startswith("https://")]
                    self.assertEqual(urlsplit(url).netloc, "wh.route4me.com")
                    self.assertEqual(urlsplit(url).path, "/modules/api/v5.0/notes" + path)
                    query = {"api_key": ["offline-key"]}
                    if name.startswith("get_notes_by_"):
                        query.update(page=["1"], per_page=["10"])
                    self.assertEqual(self.query(argv), query)
                    self.assertEqual(argv[argv.index("--request") + 1], method)
                    self.assertIn("Accept: application/json", argv)
                    if data is None:
                        self.assertNotIn("--data-binary", argv)
                        continue
                    self.assertIn("Content-Type: application/json", argv)
                    body = argv[argv.index("--data-binary") + 1]
                    self.assertEqual(body, "@" + str(file))
                    self.assertEqual(json.loads(Path(body[1:]).read_text(encoding="utf-8")), data)


if __name__ == "__main__":
    unittest.main()
