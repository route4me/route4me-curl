#!/bin/bash
set -euo pipefail

base_url=https://wh.route4me.com/modules/api/v5.0
apikey=11111111111111111111111111111111
customer_id=11111111111111111111111111111111
script_dir="$(cd -- "${BASH_SOURCE[0]%/*}" && pwd)"

curl -o update_customer_RESPONSE.json -g -X PUT -H "Accept: application/json" -H "Content-Type: application/json" -d "@$script_dir/update_customer_data.json" "$base_url/customers/$customer_id?api_key=$apikey"
