#!/bin/bash
set -euo pipefail

url=https://wh.route4me.com/modules/api/v5.0/recurring-routes
apikey=11111111111111111111111111111111
route_id=11111111111111111111111111111111
start_date=2030-01-01
end_date=2030-01-31

curl -o get_route_schedule_preview_RESPONSE.json -g -X GET -H "Accept: application/json" --get --data-urlencode "start=$start_date" --data-urlencode "end=$end_date" "$url/route-schedules/$route_id/preview?api_key=$apikey"
