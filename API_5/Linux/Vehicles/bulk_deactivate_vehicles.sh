#!/bin/bash

apikey=${ROUTE4ME_API_KEY:-11111111111111111111111111111111}
vehicle_id=${ROUTE4ME_VEHICLE_ID:-"00000000000000000000000000000000"}
second_vehicle_id=${ROUTE4ME_SECOND_VEHICLE_ID:-"11111111111111111111111111111111"}

# Configure sample inputs as described in API_5/VehicleExamples.md.
curl --get --request POST "https://wh.route4me.com/modules/api/v5.0/vehicles/bulk/deactivate" --data-urlencode "api_key=$apikey" --data-urlencode "vehicle_ids[0]=$vehicle_id" --data-urlencode "vehicle_ids[1]=$second_vehicle_id"
