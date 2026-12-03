# Route-break examples

Run the `.sh` files in `Linux/RouteBreaks` with Bash or the matching `.bat`
files in `Windows/RouteBreaks` with cmd.exe. Set `apikey` in the selected script
and replace the placeholder `route_id` in its adjacent JSON file. Adjust the
break duration and threshold before sending the request. JSON is loaded relative
to the script; response files are saved in the current directory.

| Script | Break type | Sample threshold |
| --- | --- | --- |
| `insert_break_after_travel_time` | `certain_number_of_travel_time` | 1,800 seconds |
| `insert_break_after_locations` | `certain_number_of_locations` | 7 locations |
| `insert_break_after_service_time` | `certain_number_of_service_time` | 3,600 seconds |
| `insert_break_after_elapsed_time` | `certain_number_of_total_elapsed_time` | 3,600 seconds |

Every example sends `POST /modules/api/v5.0/route-breaks` with a `route_id` array,
a `breaks` array and `replace_existing_breaks`. The sample break lasts 900 seconds.
Each break's `params` array contains the threshold for the corresponding route.
The examples use one route and one threshold; add matching entries when using
multiple routes. Set `replace_existing_breaks` according to whether existing
breaks should be replaced; the examples set it to `false`.

From the repository root, for example:

```sh
bash API_5/Linux/RouteBreaks/insert_break_after_locations.sh
```

```bat
API_5\Windows\RouteBreaks\insert_break_after_locations.bat
```

The request shape and modes follow the public
[Java RouteBreaksManager](https://github.com/route4me/route4me-java-sdk/blob/40e714958b7eddff351ec92de58939f24fb47974/src/main/java/com/route4me/sdk/services/routing/breaks/RouteBreaksManager.java),
[RouteBreaks JSON properties](https://github.com/route4me/route4me-java-sdk/blob/40e714958b7eddff351ec92de58939f24fb47974/src/main/java/com/route4me/sdk/services/routing/breaks/RouteBreaks.java)
and [break-type values](https://github.com/route4me/route4me-java-sdk/blob/40e714958b7eddff351ec92de58939f24fb47974/src/main/java/com/route4me/sdk/services/routing/breaks/RouteBreaksEnum.java).
The generic create/insert entries in issue #51 are the same endpoint exposed by
[Node.js routeBreaks](https://github.com/route4me/route4me-nodejs-sdk/blob/16eea06670dda25fd48e630a18daf045b59c3d93/src/resources/routes.js#L628);
they are covered by each of these mode-specific requests.

Hosted tests capture arguments and read JSON payloads without contacting Route4Me.
They do not validate live break placement or provider responses.
