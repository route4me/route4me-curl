# Location examples

The [Linux](Linux/Locations) and [Windows](Windows/Locations) examples cover the
seven location operations below. Replace the demo API key and customize the JSON
filters before running the appropriate `.sh` or `.bat` file. Payload files are
resolved beside each script, so another working directory can be used.

All seven requests use POST with JSON. Paths below are relative to
`https://wh.route4me.com/modules/api/v5.0/address-book/locations`.

| Example | Path | Sample request |
| --- | --- | --- |
| `get_locations_combined` | `/list/combined` | First page of combined location data |
| `get_locations_list` | `/list` | First page of location records |
| `get_locations_clustering` | `/clustering` | Clusters at zoom level 10 |
| `get_locations_heatmap` | `/heatmap` | Heatmap at zoom level 10 |
| `get_locations_territories` | `/territories` | First page of territories |
| `get_locations_export_columns` | `/export/columns` | Exportable column metadata |
| `export_locations` | `/export` | Start a CSV export with selected columns |

Empty search filters match all accessible locations. Set the filters to select
the records you need. The export example starts an export job; it saves the JSON
response and response headers to `export_locations_RESPONSE.json` and
`export_locations_HEADERS.txt`. Use the returned job information to follow the
export; this command does not download the completed CSV.

The requests follow the [published manager methods](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/LocationManagerV5.cs),
[endpoint constants](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Consts.cs),
and [request models](https://github.com/route4me/route4me-net-core/tree/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/QueryTypes/V5/Locations).
The official [list](https://integrate.route4me.com/reference/list-locations) and
[clustering](https://integrate.route4me.com/reference/get-clustered-locations)
references also specify POST and the `/address-book/locations` prefix.

The public SDK's facade methods for combined locations, clustering, heatmaps,
territories and export columns delegate to those same POST manager methods.
They do not define separate GET operations. This collection therefore has one
example per distinct request rather than duplicate GET examples for those names.

Hosted Linux and Windows checks verify the request methods, paths, payload
fields, script-relative file loading and export header capture using cURL stubs.
They make no provider requests and do not validate live responses or export jobs.
