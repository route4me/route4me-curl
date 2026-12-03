#!/bin/bash

# Replace the demo API key and sample IDs, filters or timestamps before use.
url=https://wh.route4me.com/modules/api/v5.0/orders/archive
apikey=11111111111111111111111111111111
script_dir=$(cd -- "${BASH_SOURCE[0]%/*}" && pwd)

curl -o get_archived_orders_RESPONSE.json -H "Accept: application/json" -X POST -H "Content-Type: application/json" --data-binary "@$script_dir/get_archived_orders_data.json" "$url?api_key=$apikey"
