#!/bin/bash
set -euo pipefail

url=https://api.route4me.com/api.v4/optimization_problem.php
apikey=11111111111111111111111111111111
optimization_id=11111111111111111111111111111111
destination_id=123456789
script_dir="$(cd -- "${BASH_SOURCE[0]%/*}" && pwd)"

curl -o update_optimization_destination_RESPONSE.json -g -X PUT -H "Accept: application/json" -H "Content-Type: application/json" -d "@$script_dir/update_optimization_destination_data.json" "$url?api_key=$apikey&optimization_problem_id=$optimization_id&route_destination_id=$destination_id"
