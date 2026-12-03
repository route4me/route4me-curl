#!/bin/bash
set -euo pipefail

url=https://wh.route4me.com/modules/api/v5.0/recurring-routes
apikey=11111111111111111111111111111111
schedule_id=22222222222222222222222222222222
with_routes=false

curl -o delete_schedule_RESPONSE.json -g -X DELETE -H "Accept: application/json" "$url/schedules/$schedule_id?api_key=$apikey&with_routes=$with_routes"
