# Route listing and custom-data queries

The paired scripts in `Linux/Routes` and `Windows/Routes` use `https://wh.route4me.com/modules/api/v5.0/routes`. Replace the API key and any example IDs or filters before running a chosen script. These examples retrieve route data, including the operations whose API contract uses POST.

| Script | Method and suffix | Parameters |
| --- | --- | --- |
| `list_routes` | POST to the routes collection | `limit=10&offset=0` in the query, empty JSON body |
| `list_routes_paginated` | GET `/paginate` | `page=1&per_page=10` |
| `list_routes_fallback_paginated` | GET `/fallback/paginate` | `page=1&per_page=10` |
| `get_route_datatable` | POST `/datatable` | Search text, page, page size and timezone in JSON |
| `get_route_datatable_config` | GET `/datatable/config` | API key |
| `get_route_datatable_fallback_config` | GET `/fallback/datatable/config` | API key |
| `get_bulk_route_custom_data` | POST `/custom-data/bulk` | JSON `route_ids` array |

The pagination examples request one page. Change `page` to retrieve another page; for the offset-based collection example, increment `offset` by `limit`. The public .NET SDK marks the two older paginated methods as deprecated; they remain represented here for the documented SDK compatibility operations. No API deprecation or removal is inferred from those SDK attributes.

The datatable example selects the current `GetRouteDatatableWithElasticSearch` implementation's `/routes/datatable` endpoint. The older similarly named `GetRouteDataTableWithElasticSearch` method targets a fallback path and is marked deprecated. Configuration requests use the constants shared by the public .NET and PHP SDKs, including `/routes/fallback/datatable/config`. Bulk custom data uses the current .NET `GetBulkRouteCustomData` request at `/routes/custom-data/bulk`, with one array of route IDs.

Run Linux examples with Bash and Windows examples with Command Prompt. JSON payloads are resolved beside each script, and responses are saved in the current working directory. Hosted offline checks capture the requests without querying account data.

Request sources:

- [.NET route manager](https://github.com/route4me/route4me-net-core/blob/8e08f8eb8253a8473cc7f340e1ea148041ed237a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/RouteManagerV5.cs), [query fields](https://github.com/route4me/route4me-net-core/blob/8e08f8eb8253a8473cc7f340e1ea148041ed237a/route4me-csharp-sdk/Route4MeSDKLibrary/QueryTypes/V5/RouteParametersQuery.cs) and [endpoint constants](https://github.com/route4me/route4me-net-core/blob/8e08f8eb8253a8473cc7f340e1ea148041ed237a/route4me-csharp-sdk/Route4MeSDKLibrary/Consts.cs).
- [.NET bulk custom-data request](https://github.com/route4me/route4me-net-core/blob/8e08f8eb8253a8473cc7f340e1ea148041ed237a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/RouteCustomDataManagerV5.cs).
- [PHP pagination, datatable and configuration requests](https://github.com/route4me/route4me-php-sdk/blob/0c49a0a3d9e7a2e4dafb8b2607bfcc97fa61656c/src/Route4Me/V5/Routes/AddonRoutesApi/Route.php).
