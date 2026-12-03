# Vehicle profiles

Use the Bash examples under API_5/Linux/Vehicles or the batch examples under
API_5/Windows/Vehicles. Set ROUTE4ME_API_KEY in your shell.

| Script | Request |
| --- | --- |
| list_vehicle_profiles | GET /vehicle-profiles |
| get_vehicle_profile | GET /vehicle-profiles/{id} |
| create_vehicle_profile | POST /vehicle-profiles |
| update_vehicle_profile | PATCH /vehicle-profiles/{id} |
| delete_vehicle_profile | DELETE /vehicle-profiles/{id} |

For get, update and delete, set ROUTE4ME_VEHICLE_PROFILE_ID to the profile ID.
Create and update take a JSON file path as the first argument.
An example create body is:

```json
{
  "name": "Example truck",
  "height": 2.3,
  "width": 2.4,
  "length": 6,
  "weight": 9050,
  "max_weight_per_axle": 5500,
  "height_unit": "m",
  "width_unit": "m",
  "length_unit": "m",
  "weight_unit": "lb",
  "max_weight_per_axle_unit": "lb"
}
```

For an update, send {"name":"Updated truck profile"} in the JSON file.
Set values appropriate for the selected vehicle. Update and delete act on
the profile in your account.

The
[published .NET manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/VehicleManagerV5.cs)
and [Node.js methods](https://github.com/route4me/route4me-nodejs-sdk/blob/16eea06670dda25fd48e630a18daf045b59c3d93/src/resources/vehicles-v5.js)
use the version 5 resource for list, read and delete. Single-profile requests
put the ID in the URL path.
