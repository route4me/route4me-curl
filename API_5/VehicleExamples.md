# Vehicle request examples

The examples in `API_5/Linux/Vehicles` and `API_5/Windows/Vehicles` use
`https://wh.route4me.com/modules/api/v5.0`. Set `ROUTE4ME_API_KEY` to use your key.
The default key and IDs are sample values and must be replaced for your account.

| Example name (add .sh or .bat) | Method | Path below the v5 base |
| --- | --- | --- |
| get_vehicle_track | GET | /vehicles/{vehicle_id}/track |
| get_vehicle_by_license_plate | GET | /vehicles/license |
| get_vehicles_paginated | GET | /vehicles/paginate |
| search_vehicles | POST | /vehicles/search |
| assign_vehicle | POST | /vehicles/assign |
| execute_vehicle_order | POST | /vehicles/execute |
| bulk_activate_vehicles | POST | /vehicles/bulk/activate |
| bulk_deactivate_vehicles | POST | /vehicles/bulk/deactivate |
| bulk_delete_vehicles | POST | /vehicles/bulk/delete |
| bulk_restore_vehicles | POST | /vehicles/bulk/restore |
| bulk_update_vehicles | POST | /vehicles/bulk/update |

The track example accepts `ROUTE4ME_VEHICLE_ID`, `ROUTE4ME_TRACK_START` and
`ROUTE4ME_TRACK_END`. License lookup accepts `ROUTE4ME_LICENSE_PLATE`.
Pagination accepts `ROUTE4ME_PAGE`, `ROUTE4ME_PER_PAGE` and
`ROUTE4ME_VEHICLE_STATE` (active, pending, deleted or all).

The activate/deactivate/delete/restore examples use two explicit vehicle IDs,
configured with `ROUTE4ME_VEHICLE_ID` and `ROUTE4ME_SECOND_VEHICLE_ID`.
cURL places the indexed `vehicle_ids[0]` and `vehicle_ids[1]` values in the query
while retaining the POST method, matching the pinned Node SDK.

Search, assignment, execution and bulk update read an adjacent JSON file.
Pass a file path as the first argument to use your own payload, including when
starting the script from another working directory. For example:

```sh
bash API_5/Linux/Vehicles/bulk_update_vehicles.sh "/path/to/vehicle updates.json"
```

```bat
API_5\Windows\Vehicles\bulk_update_vehicles.bat "C:\examples\vehicle updates.json"
```

Assignment uses the member ID, expiration timestamp and `force-assignment`
fields of the SDK's temporary assignment request. Replace the sample expiration
with the intended future Unix timestamp. Execution takes a vehicle ID and
coordinates; it is the vehicle order request described by the reference SDK.
Bulk updates wrap vehicle objects in a `vehicles` array.

## Coverage reconciliation

Issue #63 lists 27 SDK entries, including duplicates and existing examples:

- Existing `Linux/Vehicles/get_vehicles.sh` and its Windows counterpart cover v4
  pagination at `/modules/api/vehicles`.
- Existing `CreateAndManageVehicles/get_vehicles` examples cover v5 state filtering
  with `show=active` on `/vehicles`; there is no separate `/vehicles/state` request
  in the cited method.
- Existing `get_vehicle_job_status` and `get_vehicle_job_result` examples cover
  asynchronous job lookups and have their own hosted regression checks.
- Pending synchronization is shared with issue #57 at
  `/vehicles/sync/pending`.
- Vehicle profile list/update and capacity profile list/update overlap issues
  #62 and #60. Those resources are `/vehicle-profiles` and
  `/vehicle-capacity-profiles`, with updates targeting a profile ID. They are
  separate from assigning a vehicle to a member and looking up a vehicle by plate.
- Temporary vehicle creation and vehicle assignment are the same `/vehicles/assign`
  request. Execute-order and execute are the same `/vehicles/execute` request.
- Both license lookup entries use `/vehicles/license` with
  `vehicle_license_plate`, rather than the reported v4 vehicle endpoint.
- C# deactivate/delete/restore and Node bulk variants share their corresponding
  `/vehicles/bulk/...` paths. The C# multiple-update wrapper also uses
  POST `/vehicles/bulk/update`, rather than PUT `/vehicles` or
  POST `/vehicles/multiple`.

Contracts follow the pinned
[Node vehicle implementation](https://github.com/route4me/route4me-nodejs-sdk/blob/16eea06670dda25fd48e630a18daf045b59c3d93/src/resources/vehicles-v5.js),
[C# vehicle manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/VehicleManagerV5.cs)
and [C# endpoint constants](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Consts.cs).
Payload fields follow
[temporary assignment](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/DataTypes/V5/Vehicles/VehicleTemporary.cs),
[vehicle search](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/QueryTypes/V5/Vehicles/VehicleSearchParameters.cs)
and [vehicle order parameters](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/QueryTypes/V5/Vehicles/VehicleOrderParameters.cs).

Hosted Linux and native Windows checks capture request arguments using isolated
cURL stubs. They cover methods, paths, encoded query fields, payload shapes,
configuration overrides and prior pagination/state examples without provider calls.
