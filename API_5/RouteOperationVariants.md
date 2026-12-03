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
