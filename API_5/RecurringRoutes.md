# Recurring routes

The examples in [Linux/RecurringRoutes](Linux/RecurringRoutes) and
[Windows/RecurringRoutes](Windows/RecurringRoutes), together with the
[route-schedule examples](RouteSchedules.md), cover the recurring-route schedule
operations. Each script makes one request and writes its response to
`<example>_RESPONSE.json` in the current working directory.

Replace the dummy API key and IDs before running an example. Edit the adjacent
`*_data.json` file for requests with a body; scripts resolve these files relative
to their own location. The sample dates, time zone, assignments and every-other-day
schedule must be adjusted to your route. `schedule_uid` identifies a schedule in
assignment requests, while the copies lookup uses the field `schedule_id`.
The recurrence is a JSON-encoded **string** in the outer `schedule` field, matching
the SDK request contract.

All paths below are relative to
`https://wh.route4me.com/modules/api/v5.0/recurring-routes`.

| Example (same name for `.sh` and `.bat`) | Method | Path |
| --- | --- | --- |
| `create_schedule` | POST | `/schedules` |
| `delete_schedule` | DELETE | `/schedules/{schedule_id}?with_routes=false` |
| `get_schedules` | GET | `/schedules` |
| `create_master_route` | POST | `/master-routes` |
| `create_route_schedule` | POST | `/route-schedules` |
| `RouteSchedules/delete_route_schedule_items` | DELETE | `/route-schedules/{route_id}/items` |
| `RouteSchedules/delete_route_schedule` | DELETE | `/route-schedules/{route_id}` |
| `get_route_schedule` | GET | `/route-schedules/{route_id}` |
| `RouteSchedules/list_route_schedules` | GET | `/route-schedules` |
| `RouteSchedules/update_route_schedule` | PUT | `/route-schedules/{route_id}` |
| `is_scheduled_route_copy` | GET | `/scheduled-routes/is-copy/{route_id}` |
| `get_route_schedule_preview` | GET | `/route-schedules/{route_id}/preview?start=YYYY-MM-DD&end=YYYY-MM-DD` |
| `get_schedule` | GET | `/schedules/{schedule_id}` |
| `get_scheduled_routes_copies` | POST | `/scheduled-routes/get-copies` |
| `replace_route_schedule` | PUT | `/route-schedules/replace/{route_id}` |

Names prefixed with `RouteSchedules/` are in the sibling
[Linux/RouteSchedules](Linux/RouteSchedules) and
[Windows/RouteSchedules](Windows/RouteSchedules) directories. The other names
are in `RecurringRoutes`.

Creation, replacement, update and deletion scripts change account data when run
with a valid key. Schedule deletion defaults to `with_routes=false`; change that
only when the associated routes should also be removed. The items deletion
request accepts the route ID and has no body in the referenced SDKs.

## Contract references and ticket mapping

The methods, paths and body fields follow the public
[Node.js Schedules implementation](https://github.com/route4me/route4me-nodejs-sdk/blob/16eea06670dda25fd48e630a18daf045b59c3d93/src/resources/schedules.js)
and [PHP recurring-route implementation](https://github.com/route4me/route4me-php-sdk/blob/cae844c1b64852447acc6c50fe08b0c09ab909b6/src/Route4Me/V5/RecurringRoutes/Schedules.php).

Issue #50's two copy-status entries map to the same request:
`.NET IsRouteScheduleCopied` uses `RouteSchedulesIsCopy`, which resolves to
`/recurring-routes/scheduled-routes/is-copy`, followed by the route ID. See the
[manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/SchedulesManagerV5.cs)
and [constants](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Consts.cs).
The ticket's `/schedules/is-copied` and standalone `/api/v5.0/schedules` labels
are not the paths used by those referenced implementations. Schedule listing
and route-schedule listing are separate requests, both included here.

Hosted offline checks execute the scripts with a recording cURL substitute and
verify the method, path, query arguments and JSON bodies on Linux and Windows.
They do not call the provider or establish live account or API availability.
