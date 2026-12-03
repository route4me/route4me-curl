#!/bin/bash
set -euo pipefail

url=https://wh.route4me.com/modules/api/v5.0/recurring-routes
apikey=11111111111111111111111111111111
route_id=11111111111111111111111111111111

curl -o is_scheduled_route_copy_RESPONSE.json -g -X GET -H "Accept: application/json" "$url/scheduled-routes/is-copy/$route_id?api_key=$apikey"
