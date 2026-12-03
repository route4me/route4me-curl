#!/bin/bash
set -euo pipefail

base_url=https://wh.route4me.com/modules/api/v5.0
apikey=11111111111111111111111111111111
customer_id=11111111111111111111111111111111

curl -o delete_customer_RESPONSE.json -g -X DELETE -H "Accept: application/json" "$base_url/customers/$customer_id?api_key=$apikey"
