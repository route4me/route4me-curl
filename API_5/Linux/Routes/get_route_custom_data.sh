#!/bin/bash
set -euo pipefail

url=https://wh.route4me.com/modules/api/v5.0
apikey=11111111111111111111111111111111
route_id="11111111111111111111111111111111"

curl -o get_route_custom_data_RESPONSE.json -g -X GET -H "Accept: application/json" "$url/routes/$route_id/custom-data?api_key=$apikey"
