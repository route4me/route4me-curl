#!/bin/bash
set -euo pipefail

base_url=https://wh.route4me.com/modules/api/v5.0
apikey=11111111111111111111111111111111
profile_id=00000000-0000-0000-0000-000000000001

curl -o get_optimization_profile_RESPONSE.json -g -X GET -H "Accept: application/json" "$base_url/optimization-profiles/$profile_id?api_key=$apikey"
