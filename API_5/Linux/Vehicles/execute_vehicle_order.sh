#!/bin/bash

apikey=${ROUTE4ME_API_KEY:-11111111111111111111111111111111}
script_dir=${BASH_SOURCE[0]%/*}
if [[ "$script_dir" == "${BASH_SOURCE[0]}" ]]; then script_dir=.; fi
script_dir=$(cd -- "$script_dir" && pwd)
payload=${1:-"$script_dir/execute_vehicle_order_data.json"}

# Configure sample inputs as described in API_5/VehicleExamples.md.
curl --request POST "https://wh.route4me.com/modules/api/v5.0/vehicles/execute?api_key=$apikey" --header "Content-Type: application/json" --data-binary "@$payload"
