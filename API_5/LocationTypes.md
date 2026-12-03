# Location type examples

The [Linux](Linux/LocationTypes) and [Windows](Windows/LocationTypes) examples
cover listing, reading, updating and deleting location types. Replace the demo
API key and `example-location-type-id` with your own values. The update payload
contains a sample name, description and the required parent/child type flags.

| Example | Method and path under `https://wh.route4me.com/modules/api/v5.0` |
| --- | --- |
| `get_location_types` | GET `/address-book/locations/types` |
| `get_location_type` | GET `/address-book/locations/types/{location_type_id}` |
| `update_location_type` | PUT `/address-book/locations/types/{location_type_id}` |
| `delete_location_type` | DELETE `/address-book/locations/types/{location_type_id}` |

Run the appropriate `.sh` or `.bat` file. The update command resolves its JSON
payload beside the script, including when invoked from a different directory.
Updating and deleting affect the selected location type; the list/read examples
make GET requests only.

The routes follow the official [list](https://integrate.route4me.com/reference/list-location-types),
[read](https://integrate.route4me.com/reference/get-location-type),
[update](https://integrate.route4me.com/reference/update-location-type), and
[delete](https://integrate.route4me.com/reference/delete-location-type) contracts.
In particular, the path includes `/address-book/locations/types`, and update
and delete require the location type ID in the path.

Hosted Linux and Windows checks capture the commands and inspect the update
payload without provider requests. They validate request construction rather
than live credentials, account permissions or server behavior.
