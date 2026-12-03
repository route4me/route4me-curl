#!/bin/bash
set -euo pipefail

url=https://wh.route4me.com/modules/api/v5.1/routes
apikey=11111111111111111111111111111111
script_path=${BASH_SOURCE[0]}
[[ $script_path == /* ]] || script_path=./$script_path
script_dir=$(cd -- "${script_path%/*}/" && pwd)

curl -o get_routes_by_created_date_RESPONSE.json -g -X POST -H "Accept: application/json" -H "Content-Type: application/json" -d "@$script_dir/get_routes_by_created_date_data.json" "$url?api_key=$apikey"
