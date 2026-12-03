# Legacy route actions

These paired examples supplement the existing route and address scripts. Replace the dummy API key and IDs before running one. Both operations change the selected account data, including the legacy departure action whose referenced contract uses GET.

| Example | Location under Linux or Windows | Request |
| --- | --- | --- |
| `delete_route_destinations_action` | `Route` | POST `/actions/route/delete_route_destination.php?format=json`, with multipart field `route_destination_ids` containing comma-separated destination IDs |
| `mark_address_departed_legacy_get` | `Addresses` | GET `/api/route/mark_address_departed.php`, with `route_id`, `address_id` and `is_departed` query parameters |

Both use `https://api.route4me.com` and include `api_key` in the query. The deletion example uses cURL's `-F` option so cURL constructs the multipart boundary. The departure example follows the GET contract in the cited C# `MarkAddressDeparted` method; the existing PUT departure examples are separate variants and remain available.

The original capability inventory labels the latter method as PUT `/api.v4/address.php`, but that is not the path or method used by the cited implementation. The deletion action is also separate from the existing DELETE address examples.

Responses are saved in the current working directory. Hosted offline capture checks verify the method, exact path, query fields and multipart IDs on Linux and Windows without changing account data.

Sources: [PHP destination deletion method](https://github.com/route4me/route4me-php-sdk/blob/0c49a0a3d9e7a2e4dafb8b2607bfcc97fa61656c/src/Route4Me/Address.php), [PHP endpoint constants](https://github.com/route4me/route4me-php-sdk/blob/0c49a0a3d9e7a2e4dafb8b2607bfcc97fa61656c/src/Route4Me/Enum/Endpoint.php), [C# departure method](https://github.com/route4me/route4me-csharp-sdk/blob/8fa64f432f07460c29192592ade4db827cd558f2/route4me-csharp-sdk/Route4MeSDKLibrary/Route4MeManager.cs), and [C# endpoint constants](https://github.com/route4me/route4me-csharp-sdk/blob/8fa64f432f07460c29192592ade4db827cd558f2/route4me-csharp-sdk/Route4MeSDKLibrary/Consts.cs).
