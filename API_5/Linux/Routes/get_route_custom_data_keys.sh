#!/bin/bash
set -euo pipefail

url=https://wh.route4me.com/modules/api/v5.0
apikey=11111111111111111111111111111111

curl -o get_route_custom_data_keys_RESPONSE.json -g -X GET -H "Accept: application/json" "$url/routes/custom-data/keys?api_key=$apikey"
