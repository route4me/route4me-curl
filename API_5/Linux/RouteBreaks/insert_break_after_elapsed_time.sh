#!/bin/bash
set -euo pipefail

url=https://wh.route4me.com/modules/api/v5.0/route-breaks
apikey=11111111111111111111111111111111
script_dir="$(cd -- "${BASH_SOURCE[0]%/*}" && pwd)"

curl -o insert_break_after_elapsed_time_RESPONSE.json -g -X POST -H "Accept: application/json" -H "Content-Type: application/json" -d "@$script_dir/insert_break_after_elapsed_time_data.json" "$url?api_key=$apikey"
