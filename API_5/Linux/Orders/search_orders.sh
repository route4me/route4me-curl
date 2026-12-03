#!/bin/bash

# Replace the demo API key and sample IDs, filters or timestamps before use.
url=https://wh.route4me.com/modules/api/v5.0/orders-platform
apikey=11111111111111111111111111111111
script_path=${BASH_SOURCE[0]}
[[ $script_path == /* ]] || script_path=./$script_path
script_dir=$(cd -- "${script_path%/*}/" && pwd)

curl -o search_orders_RESPONSE.json -H "Accept: application/json" -X POST -H "Content-Type: application/json" --data-binary "@$script_dir/search_orders_data.json" "$url?api_key=$apikey"
