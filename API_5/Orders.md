# Order examples

The [Linux](Linux/Orders) and [Windows](Windows/Orders) examples cover the v5
requests below. Replace the demo API key, all-zero sample UUIDs, numeric order
ID and JSON filter values before use. Each new payload is loaded beside its
script, including when the script is launched from another directory.

| Example | Request under `https://wh.route4me.com/modules/api/v5.0` |
| --- | --- |
| `get_archived_orders` | POST `/orders/archive` to read archived records |
| `search_orders` | POST `/orders-platform` with selected order UUIDs |
| `get_order_custom_fields` | GET `/orders-platform/order-custom-user-fields` |
| `update_order_custom_field` | PUT `/orders-platform/order-custom-user-fields/{uuid}` |
| `delete_order_custom_field` | DELETE `/orders-platform/order-custom-user-fields/{uuid}` |
| `get_order_history` | GET `/orders/history` with an order ID |
| `get_order_groups` | POST `/orders/aggregation/combined` with dates and statuses |

Archive retrieval does not archive or modify orders. Its sample requests the
first page; use a returned cursor for later pages. Search and group payloads
contain sample IDs/dates that must be customized. Group status `15` means
scheduled in the published Python SDK.

The new `get_orders_updates` examples in [Linux/Orders](../Linux/Orders) and
[Windows/Orders](../Windows/Orders) use GET
`https://api.route4me.com/api.v4/orders/changes.php` with `last_known_ts`.
Set that timestamp to the last update time you have processed.

Filtering orders by scheduled date was already covered by
`get_orders_by_scheduled_date.sh` / `.bat` and its JSON file in those v4 folders.
Run those existing examples from their containing directory. The existing
`CustomOrderFields` examples target the separate v4 custom-field API and remain
available.

The [C# order manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/OrderManagerV5.cs)
and [constants](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Consts.cs)
define the search, archive, history, custom-field and updates routes.
The PHP custom-field methods use the same
[`/orders-platform/order-custom-user-fields` resource](https://github.com/route4me/route4me-php-sdk/blob/cae844c1b64852447acc6c50fe08b0c09ab909b6/src/Route4Me/V5/Enum/Endpoint.php):
the duplicated GET and DELETE entries in the coverage request therefore map to
one example each. C# and Node.js history methods likewise use the same v5
`/orders/history` resource, not a separate v4 history endpoint.
The [group request](https://github.com/route4me/route4me-python-sdk/blob/ba72e2f1bc3a0e63f921b3ab6212cccac027b6fc/route4me/orders_group.py)
uses the [v5 aggregation endpoint](https://github.com/route4me/route4me-python-sdk/blob/ba72e2f1bc3a0e63f921b3ab6212cccac027b6fc/route4me/api_endpoints.py).

Hosted Linux and Windows checks capture requests and inspect payloads without
provider calls or live credentials. They validate request construction only.
