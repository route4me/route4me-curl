# Vehicle locations and tracking examples

`Linux/Vehicles/get_vehicle_locations.sh` and
`Windows/Vehicles/get_vehicle_locations.bat` retrieve the latest locations for
the selected vehicles. Set `apikey`, `vehicle_id_one` and `vehicle_id_two` before
running the script. Remove one `--data-urlencode` argument for a single vehicle,
or add more `ids[]` arguments for additional vehicles. cURL encodes the filter
values and places them in the GET query; no JSON request body is sent.

From the repository root:

```sh
bash API_5/Linux/Vehicles/get_vehicle_locations.sh
```

```bat
API_5\Windows\Vehicles\get_vehicle_locations.bat
```

The endpoint and repeated `ids[]` filter follow
[VehicleManagerV5.GetVehicleLocations](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/VehicleManagerV5.cs#L777)
and the API base URL in
[Consts.cs](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Consts.cs).

The other operations in issue #40 already have examples on both platforms:

| Operation | Existing example relative to `Linux` or `Windows` |
| --- | --- |
| Device location history / GPS tracks / route format / time period | `Tracking/get_device_location_history` (`.sh` or `.bat`) |
| Device location history bounded by dates | `Tracking/get_device_location_history_time_range` (`.sh` or `.bat`) |
| Verify device license | `Members/device_license_record` (`.sh` or `.bat`) |

Those paths are relative to the repository root, outside `API_5`. The five
tracking-history labels describe the same endpoint with period, format and
optional date-range parameters; they are not five missing endpoints.

Hosted tests capture the new vehicle-location request arguments without
contacting Route4Me. Live location responses are not tested.
