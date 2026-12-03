# Telematics examples

The Bash and Windows examples use the same request contracts. Replace the sample
API key, member ID, gateway token, connection token and vendor credentials before
running an example. The gateway token returned by member registration is distinct
from the Route4Me API key. Vendor credentials and additional fields depend on the
selected vendor; edit the adjacent create/update JSON payload as needed.

| Operation | Examples in Linux/Telematics and Windows/Telematics | Request |
| --- | --- | --- |
| Register member | `register_member` | GET `https://api.route4me.com/api.v4/telematics/register.php`, API key and member ID |
| List connections | `get_connections` | GET `/api.v4/telematics/connections.php`, gateway API token |
| Get one connection | `get_connection` | Same GET with connection token |
| Create connection | `register_connection` | POST `/api.v4/telematics/connections.php`, gateway API token and JSON credentials |
| Update connection | `update_connection` | PUT to the same endpoint, both tokens and JSON credentials |
| Delete connection | `delete_connection` | DELETE to the same endpoint with both tokens |
| Gateway vendor information | `get_vendors_connection_info` | GET `/api.v4/telematics/vendors.php`, gateway API token |
| Public vendor catalog (existing) | `get_vendors` | GET `https://telematics.route4me.com/api/vendors.php`, API key |
| One catalog vendor (existing) | `get_single_vendor` | Same catalog GET with `vendor_id` |
| Vendor comparison (existing) | `get_comparisons` | Same catalog GET with comma-separated `vendors` |

The production v5 list-or-fetch example is
`API_5/Linux/Telematics/get_connections.sh` or
`API_5/Windows/Telematics/get_connections.bat`. It sends GET to
`https://wh.route4me.com/modules/api/v5.0/telematics/connections` with
`ROUTE4ME_API_KEY`. Set `ROUTE4ME_CONNECTION_TOKEN` to filter for a connection;
leave it unset to list connections. Optional `ROUTE4ME_PAGE` and
`ROUTE4ME_PER_PAGE` default to 1 and 10. The documented bounds are page >= 1
and per_page from 1 to 100. cURL encodes all query values.

The vehicle synchronization example is
`API_5/Linux/Vehicles/sync_pending_telematics.sh` or
`API_5/Windows/Vehicles/sync_pending_telematics.bat`. It posts JSON to
`https://wh.route4me.com/modules/api/v5.0/vehicles/sync/pending` using the API key.
Replace the gateway connection/vehicle IDs and vehicle properties in the adjacent
payload with values for your vehicle. Further vehicle properties can be supplied
as required for that vehicle. New JSON examples locate their payload beside the
script, so they can be started from another working directory.

## Contract references and duplicate reports

The production gateway contracts and JSON request bodies follow the pinned
[Python telematics implementation](https://github.com/route4me/route4me-python-sdk/blob/ba72e2f1bc3a0e63f921b3ab6212cccac027b6fc/route4me/telematics.py)
and its [endpoint constants](https://github.com/route4me/route4me-python-sdk/blob/ba72e2f1bc3a0e63f921b3ab6212cccac027b6fc/route4me/api_endpoints.py).
The two register-member entries in issue #57 describe one operation.
The Java method named `getTelematicsVendor` returns vendor information using only
an API token; it does not select a vendor by ID. It is covered by
`get_vendors_connection_info`, as is Python's `get_vendors_info`.
Python's catalog lookup/list/comparison methods use the separate public catalog
endpoint already covered by the existing scripts.
See the pinned [Java gateway implementation](https://github.com/route4me/route4me-java-sdk/blob/40e714958b7eddff351ec92de58939f24fb47974/src/main/java/com/route4me/sdk/services/telematics/TelematicsManager.java).

The older pinned C# `TelematicsManagerV5` list/by-token methods and their
`Route4MeManagerV5` wrappers referenced by issue #57 use a SwaggerHub virtual
server through `R4MEInfrastructureSettingsV5.TelematicsConnection`.
Those pinned references alone did not establish the production v5 route.
The current official [List Telematics Connections reference](https://integrate.route4me.com/reference/list-telematics-connections)
does document GET `/modules/api/v5.0/telematics/connections` with API-key
authentication and optional connection-token and pagination filters. The v5
examples above follow that production contract. The older mock references and
the reported `/api.v4/telematics.php` path remain distinct; they are not used by
the examples.
See the pinned [manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/TelematicsManagerV5.cs)
and [endpoint constants](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Consts.cs).

Vehicle synchronization follows the same constants file and the pinned
[vehicle manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/VehicleManagerV5.cs),
with the [gateway vehicle fields](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/QueryTypes/V5/Vehicles/VehicleTelematicsSync.cs).
Its route is `/api/v5.0/vehicles/sync/pending`, not the reported
`/api.v5/telematics/sync`.

Hosted regression checks capture request arguments with network-free cURL stubs
on Bash and native Windows cmd. They verify routing, token placement, JSON
payloads, v5 list/filter query fields and pagination. Existing vendor-comparison
response conversion is stubbed separately;
these checks do not validate response formatting or provider acceptance.
