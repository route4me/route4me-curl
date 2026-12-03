#!/bin/bash
set -euo pipefail

url=https://wh.route4me.com/modules/api/v5.0/recurring-routes
apikey=11111111111111111111111111111111

curl -o get_route_schedules_RESPONSE.json -g -X GET -H "Accept: application/json" "$url/route-schedules?api_key=$apikey"
