#!/bin/bash
set -euo pipefail

url=https://wh.route4me.com/modules/api/v5.0/recurring-routes
apikey=11111111111111111111111111111111
script_dir="$(cd -- "${BASH_SOURCE[0]%/*}" && pwd)"

curl -o create_route_schedule_RESPONSE.json -g -X POST -H "Accept: application/json" -H "Content-Type: application/json" -d "@$script_dir/create_route_schedule_data.json" "$url/route-schedules?api_key=$apikey"
