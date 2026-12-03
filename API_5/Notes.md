# Route notes

Run the examples with Bash from API_5/Linux/Notes or with cmd.exe from
API_5/Windows/Notes. Set ROUTE4ME_API_KEY in your shell.

| Script | Request and inputs |
| --- | --- |
| create_note | POST /notes with a JSON file argument |
| bulk_create_notes | POST /notes/bulk-create with a JSON file argument |
| create_note_custom_type | POST /notes/custom-types with a JSON file argument |
| update_note | POST /notes/{note_id} with a JSON file argument and ROUTE4ME_NOTE_ID |
| delete_note | DELETE /notes/{note_id} with ROUTE4ME_NOTE_ID |
| get_note | GET /notes/{note_id} with ROUTE4ME_NOTE_ID |
| get_note_custom_types | GET /notes/custom-types |
| get_notes_by_route | GET /notes/route/{route_id} with ROUTE4ME_ROUTE_ID |
| get_notes_by_destination | GET /notes/destination/{route_destination_id} with ROUTE4ME_DESTINATION_ID |

The list examples fetch page 1 with 10 entries. Use IDs from your account.
Create and update scripts require an explicit JSON filename. Delete acts on
the note identified by ROUTE4ME_NOTE_ID. The earlier Windows
add_notes_to_route.bat example remains available.

For a single note, use a JSON file such as:

```json
{"route_id":"AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA","address_id":12345,"strNoteContents":"Example delivery note","device_type":"web"}
```

Replace the example route and destination IDs. For bulk creation, use a
notes array of those objects and set the outer device_type to web. An update
can send {"strNoteContents":"Updated example note","device_type":"web"}.
A custom type can send
{"note_custom_type":"Delivery outcome","note_custom_type_values":["Delivered","Rescheduled"],"note_custom_field_type":1}.

The paths and fields follow the published
[notes manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/NotesManagerV5.cs)
and [endpoint constants](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Consts.cs).
