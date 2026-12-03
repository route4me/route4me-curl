# Route schedules

The paired scripts in `Linux/RouteSchedules` and `Windows/RouteSchedules` use `https://wh.route4me.com/modules/api/v5.0/recurring-routes`. Replace the API key, route and schedule IDs, and assignment IDs with values from your account before running a chosen example. Each script is independent; running an update or deletion changes the selected account data.

| Example | Request |
| --- | --- |
| `update_schedule` | PUT `/schedules/{schedule_uid}` |
| `list_route_schedules` | GET `/route-schedules` |
| `update_route_schedule` | PUT `/route-schedules/{route_id}` |
| `delete_route_schedule` | DELETE `/route-schedules/{route_id}` |
| `delete_route_schedule_items` | DELETE `/route-schedules/{route_id}/items` |
| `delete_multiple_route_schedules` | One DELETE `/route-schedules/{route_id}` for each of two example route IDs |

The schedule update supplies a daily schedule as a JSON **string** in the outer JSON payload, matching the public PHP example. The example sets `enabled` to false, clears the date blacklist, and selects `America/New_York`; adjust these values before updating an existing schedule. The route-schedule update assigns the selected schedule, member and vehicle to a route.

The multiple-route deletion example loops over explicit route IDs and saves each response separately. It is a sequence of individual requests, with no transaction or automatic retry. The public PHP method named `deleteRouteSchedules` takes one route ID and uses the single-route path; it does not call a `/bulk` endpoint. Likewise, the older inventory spellings `/api.v5/route-schedule` and `/api/v5.0/route-schedules` resolve to the recurring-routes prefix shown here.

The schedule calendar is already demonstrated by [Linux](../Linux/Route/get_schedule_calendar.sh) and [Windows](../Windows/Route/get_schedule_calendar.bat) examples at `https://api.route4me.com/api/schedule_calendar_data.php`. Select the date range and timezone offset and use an account with the required subscription.

JSON files are resolved beside each script, so the examples can run from another working directory. Responses are saved in the current working directory. Hosted offline regression checks capture the expanded requests on Linux and Windows without calling Route4Me.

Request contracts:

- [PHP schedule methods](https://github.com/route4me/route4me-php-sdk/blob/0c49a0a3d9e7a2e4dafb8b2607bfcc97fa61656c/src/Route4Me/V5/RecurringRoutes/Schedules.php), [endpoint constants](https://github.com/route4me/route4me-php-sdk/blob/0c49a0a3d9e7a2e4dafb8b2607bfcc97fa61656c/src/Route4Me/V5/Enum/Endpoint.php), and [schedule update example](https://github.com/route4me/route4me-php-sdk/blob/0c49a0a3d9e7a2e4dafb8b2607bfcc97fa61656c/examples/RecurringRoutes/UpdateSchedule.php).
- [.NET route-schedule list and deletion methods](https://github.com/route4me/route4me-net-core/blob/8e08f8eb8253a8473cc7f340e1ea148041ed237a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/SchedulesManagerV5.cs).
