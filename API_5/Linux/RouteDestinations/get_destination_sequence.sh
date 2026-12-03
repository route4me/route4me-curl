#!/bin/bash
set -euo pipefail

url=https://wh.route4me.com/modules/api/v5.0
apikey=11111111111111111111111111111111
script_dir="$(cd -- "${BASH_SOURCE[0]%/*}" && pwd)"

curl -o get_destination_sequence_RESPONSE.json -g -X POST -H "Accept: application/json" -H "Content-Type: application/json" -d "@$script_dir/get_destination_sequence_data.json" "$url/route-destinations/sequence?api_key=$apikey"
