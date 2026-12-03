#!/bin/bash

url=https://wh.route4me.com/modules/api/v5.0/recurring-routes/route-schedules
apikey=11111111111111111111111111111111
route_ids=(00000000000000000000000000000000 11111111111111111111111111111111)

# Send one established route-schedule deletion request per route ID.
for route_id in "${route_ids[@]}"; do
    curl -o "delete_route_schedule_${route_id}_RESPONSE.json" -X DELETE -H "Accept: application/json" "$url/$route_id?api_key=$apikey"
done
