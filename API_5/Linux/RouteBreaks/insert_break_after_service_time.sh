#!/bin/bash
set -euo pipefail

url=https://wh.route4me.com/modules/api/v5.0/route-breaks
apikey=11111111111111111111111111111111
script_path=${BASH_SOURCE[0]}
[[ $script_path == /* ]] || script_path=./$script_path
script_dir=$(cd -- "${script_path%/*}/" && pwd)

curl -o insert_break_after_service_time_RESPONSE.json -g -X POST -H "Accept: application/json" -H "Content-Type: application/json" -d "@$script_dir/insert_break_after_service_time_data.json" "$url?api_key=$apikey"
