# Additional route and destination operations

Set ROUTE4ME_API_KEY in the shell. Use the Bash scripts in the Linux
directories or the batch scripts in the Windows directories.

| Script | Request and inputs |
| --- | --- |
| lookup_route_for_new_destination | POST /modules/api/v5.0/routes/lookup-for-new-destination. Pass a JSON file with location and insertion criteria. |
| rename_route | POST /actions/route/rename_route.php. Set ROUTE4ME_ROUTE_ID and ROUTE4ME_ROUTE_NAME. |
| remove_route_destination_by_id | DELETE /api.v4/route.php. Set ROUTE4ME_ROUTE_ID and ROUTE4ME_DESTINATION_ID. |
| mark_address_visited_route_action | PUT /api/route/mark_address_visited.php. Set ROUTE4ME_ROUTE_ID, ROUTE4ME_DESTINATION_ID, and ROUTE4ME_MEMBER_ID. |
| mark_address_visited_and_departed | PUT /api.v4/address.php. Set route and destination IDs and pass a JSON file with is_visited and is_departed. |
| update_route_address_with_addresses | PUT /api.v4/address.php. Set route and destination IDs and pass a JSON file with addresses and, where applicable, parameters. |

The following paired examples are in `API_5/Linux/Routes` and
`API_5/Windows/Routes`. Edit their dummy API key and adjacent `*_data.json`
files before running them. They read the JSON file beside the script, make one
request and save `<example>_RESPONSE.json` in the working directory.

| Script | Request and JSON body |
| --- | --- |
| get_routes_fallback_datatable | POST /modules/api/v5.0/routes/fallback/datatable with page, per_page and timezone. |
| get_routes_by_timezone | POST /modules/api/v5.1/routes with filters.schedule_date, timezone, order_by, page and per_page. |
| get_routes_by_created_date | POST /modules/api/v5.1/routes with filters.created_date, page and per_page. |
| get_routes_list | POST /modules/api/v5.0/routes/list with filters.route_id. |

The date-filter examples select different date properties on the same V5.1
endpoint. Replace their date ranges with the period to retrieve. The timezone
example includes the empty `filters.query` field used by the Java SDK; its
scheduled-date property is `schedule_date`, not `scheduled_for`. Pagination
settings retrieve one page and do not automatically follow later pages.
The `/routes/list` example places the route filter in its JSON body and is
separate from the `/routes` collection example.

The fallback table follows the
[PHP method](https://github.com/route4me/route4me-php-sdk/blob/cae844c1b64852447acc6c50fe08b0c09ab909b6/src/Route4Me/V5/Routes/AddonRoutesApi/Route.php#L221)
and [endpoint constants](https://github.com/route4me/route4me-php-sdk/blob/cae844c1b64852447acc6c50fe08b0c09ab909b6/src/Route4Me/V5/Enum/Endpoint.php).
The timezone request follows the Java
[routing method](https://github.com/route4me/route4me-java-sdk/blob/40e714958b7eddff351ec92de58939f24fb47974/src/main/java/com/route4me/sdk/services/routing/RoutingManager.java#L192),
[request model](https://github.com/route4me/route4me-java-sdk/blob/40e714958b7eddff351ec92de58939f24fb47974/src/main/java/com/route4me/sdk/services/routing/search/RouteSearch.java)
and [filter model](https://github.com/route4me/route4me-java-sdk/blob/40e714958b7eddff351ec92de58939f24fb47974/src/main/java/com/route4me/sdk/services/routing/search/RouteSearchFilter.java).
The created-date and route-list examples follow the .NET
[manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/RouteManagerV5.cs),
[filter model](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/QueryTypes/V5/RouteFilterParameters.cs)
and [route query model](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/QueryTypes/V5/RouteParametersQuery.cs).

For a lookup, the JSON body can contain:

```json
{
  "route_info_server": "v5",
  "scheduled_for": "2030-01-01",
  "lat": 39.96,
  "lng": -83.01,
  "insert_mode": "optimal_anywhere",
  "recommend_by": "duration",
  "lookup_results_limit": 5
}
```

The rename and lookup examples follow the
[published Java routing code](https://github.com/route4me/route4me-java-sdk/blob/40e714958b7eddff351ec92de58939f24fb47974/src/main/java/com/route4me/sdk/services/routing/RoutingManager.java#L265)
and [dynamic insert manager](https://github.com/route4me/route4me-java-sdk/blob/40e714958b7eddff351ec92de58939f24fb47974/src/main/java/com/route4me/sdk/services/routing/dynamic/insert/DynamicInsertManager.java#L55).
The two query-only legacy variants follow the
[published Go routing code](https://github.com/route4me/route4me-go-sdk/blob/725323655d28f11dfdd58fa0ae76a93db9989994/routing/routing.go).
The JSON route address update follows the
[published PHP route](https://github.com/route4me/route4me-php-sdk/blob/cae844c1b64852447acc6c50fe08b0c09ab909b6/src/Route4Me/Route.php#L659)
and [address](https://github.com/route4me/route4me-php-sdk/blob/cae844c1b64852447acc6c50fe08b0c09ab909b6/src/Route4Me/Address.php#L138)
methods. Use IDs from your account for operations that change a route.
