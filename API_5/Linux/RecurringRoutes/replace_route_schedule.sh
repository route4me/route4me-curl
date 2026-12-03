#!/bin/bash
set -euo pipefail

url=https://wh.route4me.com/modules/api/v5.0/recurring-routes
apikey=11111111111111111111111111111111
route_id=11111111111111111111111111111111
script_path=${BASH_SOURCE[0]}
[[ $script_path == /* ]] || script_path=./$script_path
script_dir=$(cd -- "${script_path%/*}/" && pwd)

curl -o replace_route_schedule_RESPONSE.json -g -X PUT -H "Accept: application/json" -H "Content-Type: application/json" -d "@$script_dir/replace_route_schedule_data.json" "$url/route-schedules/replace/$route_id?api_key=$apikey"
