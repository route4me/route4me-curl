#!/bin/bash
set -euo pipefail

url=https://wh.route4me.com/modules/api/v5.0/recurring-routes
apikey=11111111111111111111111111111111
route_id=11111111111111111111111111111111
script_dir="$(cd -- "${BASH_SOURCE[0]%/*}" && pwd)"

curl -o update_route_schedule_RESPONSE.json -g -X PUT -H "Accept: application/json" -H "Content-Type: application/json" -d "@$script_dir/update_route_schedule_data.json" "$url/route-schedules/$route_id?api_key=$apikey"
