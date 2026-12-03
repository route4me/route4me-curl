#!/bin/bash

url=https://wh.route4me.com/modules/api/v5.0/vehicles/sync/pending
apikey=11111111111111111111111111111111
script_dir=$(cd -- "${BASH_SOURCE[0]%/*}" && pwd)

# Replace the gateway IDs and vehicle fields in the adjacent JSON file.
curl -X POST "$url?api_key=$apikey" -H "Content-Type: application/json" --data-binary "@$script_dir/sync_pending_telematics_data.json"
