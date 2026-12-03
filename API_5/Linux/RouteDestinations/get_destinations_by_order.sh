#!/bin/bash
set -euo pipefail

url=https://wh.route4me.com/modules/api/v5.0
apikey=11111111111111111111111111111111
order_uuid="11111111-1111-4111-8111-111111111111"

curl -o get_destinations_by_order_RESPONSE.json -g -X GET -H "Accept: application/json" "$url/route-destinations/order/$order_uuid?api_key=$apikey"
