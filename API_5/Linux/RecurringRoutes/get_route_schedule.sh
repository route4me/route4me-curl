#!/bin/bash
set -euo pipefail

url=https://wh.route4me.com/modules/api/v5.0/recurring-routes
apikey=11111111111111111111111111111111
route_id=11111111111111111111111111111111

curl -o get_route_schedule_RESPONSE.json -g -X GET -H "Accept: application/json" "$url/route-schedules/$route_id?api_key=$apikey"
