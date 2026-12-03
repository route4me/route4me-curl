# Vehicle capacity profiles

Use the Bash examples under API_5/Linux/Vehicles or the batch examples under
API_5/Windows/Vehicles. Set ROUTE4ME_API_KEY in your shell.

| Script | Request |
| --- | --- |
| list_vehicle_capacity_profiles | GET /vehicle-capacity-profiles |
| get_vehicle_capacity_profile | GET /vehicle-capacity-profiles/{id} |
| create_vehicle_capacity_profile | POST /vehicle-capacity-profiles |
| update_vehicle_capacity_profile | PATCH /vehicle-capacity-profiles/{id} |
| delete_vehicle_capacity_profile | DELETE /vehicle-capacity-profiles/{id} |

For get, update and delete, set ROUTE4ME_VEHICLE_CAPACITY_PROFILE_ID to the profile ID.
Create and update take a JSON file path as the first argument.
An example create body is:

```json
{
  "name": "Example capacity",
  "max_volume": 25,
  "max_weight": 1000,
  "max_items_number": 100,
  "max_revenue": 250,
  "max_volume_unit": "m3",
  "max_weight_unit": "kg"
}
```

For an update, send {"name":"Updated capacity","max_items_number":90} in the JSON file.
Set values appropriate for the selected vehicle. Update and delete act on
the profile in your account.

The
[published .NET manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/VehicleManagerV5.cs)
and [Node.js methods](https://github.com/route4me/route4me-nodejs-sdk/blob/16eea06670dda25fd48e630a18daf045b59c3d93/src/resources/vehicles-v5.js)
use the version 5 resource for list, read and delete. Single-profile requests
put the ID in the URL path.
