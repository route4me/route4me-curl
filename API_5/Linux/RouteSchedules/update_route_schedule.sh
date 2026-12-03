#!/bin/bash

url=https://wh.route4me.com/modules/api/v5.0/recurring-routes/route-schedules
apikey=11111111111111111111111111111111
route_id=00000000000000000000000000000000

script_path=${BASH_SOURCE[0]}
case "$script_path" in */*) script_dir=${script_path%/*} ;; *) script_dir=. ;; esac
curl -o update_route_schedule_RESPONSE.json -X PUT -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@$script_dir/update_route_schedule_data.json" "$url/$route_id?api_key=$apikey"
