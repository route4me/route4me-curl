# Destination queries and route custom data

Paired Linux and Windows examples cover the following API V5 requests. Paths
are relative to `https://wh.route4me.com/modules/api/v5.0`; each request also
includes `api_key`. Replace the dummy key, route and destination IDs, order UUID,
label code and columns configurator key with values from your account.

| Directory | Example (`.sh` or `.bat`) | Request |
| --- | --- | --- |
| `RouteDestinations` | `get_destination` | GET `/route-destinations/{destination_id}` |
| `RouteDestinations` | `get_destination_by_label_code` | GET `/route-destinations/sorting?label_code=...` |
| `RouteDestinations` | `get_destination_columns` | GET `/route-destinations/columns?columns_configurator_key=...` |
| `RouteDestinations` | `get_destination_fields` | GET `/route-destinations/list/fields` |
| `RouteDestinations` | `get_destinations_by_order` | GET `/route-destinations/order/{order_uuid}` |
| `RouteDestinations` | `get_destinations_list` | POST `/route-destinations/list` |
| `RouteDestinations` | `get_destination_sequence` | POST `/route-destinations/sequence` |
| `Routes` | `get_route_custom_data` | GET `/routes/{route_id}/custom-data` |
| `Routes` | `update_route_custom_data` | PUT `/routes/{route_id}/custom-data` |
| `Routes` | `get_route_custom_data_keys` | GET `/routes/custom-data/keys` |

See [Linux destinations](Linux/RouteDestinations),
[Windows destinations](Windows/RouteDestinations), [Linux routes](Linux/Routes)
and [Windows routes](Windows/Routes). Scripts load adjacent `*_data.json` files
relative to their own directory and save `<example>_RESPONSE.json` in the
working directory. Query text is passed through cURL's URL encoding option, so
spaces and ampersands remain part of the selected value.

The destination-list body includes a route filter, selected fields and page
settings. It retrieves one page; edit `page` and `per_page` to retrieve another.
The sequence body contains coordinates; the response's optimized sequence
contains zero-based indices into that input array.

The custom-data update sends a plain JSON dictionary of string values. Running
it with a valid key changes the selected route and replaces its custom-data
dictionary: include all keys that should remain. It does not wrap the values in
a `custom_data` property.

## Contract references and scope

The examples follow the public .NET
[destination manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/RouteDestinationsManagerV5.cs),
[list request model](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/DataTypes/V5/RouteDestinations/GetDestinationsRequest.cs),
[sequence model](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/DataTypes/V5/RouteDestinations/SequenceRequest.cs),
[custom-data manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/RouteCustomDataManagerV5.cs)
and [endpoint constants](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Consts.cs).

These ten operations complement the [additional route operations](RouteOperationVariants.md)
for issue #56. Its two custom-data-read rows
refer to the same GET request, and its two custom-data-key rows refer to the
same keys request. The ticket's `/api.v4/route.php` labels for filtered route
queries and the fallback table differ from the V5.1 and V5.0 endpoints used by
the cited SDK implementations and documented in that guide.

Hosted offline checks execute each new example using a recording cURL
substitute on Linux and native Windows. They verify the expanded method, URL,
query arguments and JSON body without provider calls; they do not establish
live API availability.
