# Route-status examples

Use the `.sh` files in `Linux/RouteStatus` with Bash or the matching `.bat` files
in `Windows/RouteStatus` with cmd.exe.

| Operation | Script | Method and path |
| --- | --- | --- |
| Get status | `get_route_status` | `GET /route-status/{route_id}` |
| Get history | `get_route_status_history` | `GET /route-status/{route_id}/history` |
| Roll back | `rollback_route_status` | `GET /route-status/{route_id}/rollback` |
| Set/update status | `update_route_status` | `POST /route-status/{route_id}` |
| Set planned status | `set_planned_route_status` | `POST /route-status/planned` |

Set `apikey` and `route_id` in the selected script. For updates, edit the adjacent
JSON file: use your event time (Unix seconds), coordinates and desired status.
For planned status, replace the placeholder `route_ids` in its JSON file. Scripts
find JSON relative to their location and save responses in the current directory.
For example, from the repository root:

```sh
bash API_5/Linux/RouteStatus/get_route_status.sh
```

```bat
API_5\Windows\RouteStatus\get_route_status.bat
```

The five contracts follow the public
[RouteStatusManagerV5](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/RouteStatusManagerV5.cs)
and [Node.js route-status methods](https://github.com/route4me/route4me-nodejs-sdk/blob/16eea06670dda25fd48e630a18daf045b59c3d93/src/resources/routes.js#L646).
The API base URL follows
[Consts.cs](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Consts.cs).

The nine entries in issue #36 describe these same five operations. Its two
rollback entries use the route-ID rollback path above; its three set/update
entries use `POST /route-status/{route_id}`; its two planned entries use
`POST /route-status/planned`. The cited implementations do not use a collection
rollback endpoint or a separate v4 route-status endpoint for those operations.

Hosted tests validate request construction and local JSON payloads without
contacting Route4Me. Live status transitions and responses are not tested.
