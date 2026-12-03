#!/bin/bash

apikey=${ROUTE4ME_API_KEY:-11111111111111111111111111111111}
vehicle_id=${ROUTE4ME_VEHICLE_ID:-"00000000000000000000000000000000"}
start=${ROUTE4ME_TRACK_START:-"2026-01-01"}
end=${ROUTE4ME_TRACK_END:-"2026-01-02"}

# Configure sample inputs as described in API_5/VehicleExamples.md.
curl --get --request GET "https://wh.route4me.com/modules/api/v5.0/vehicles/$vehicle_id/track" --data-urlencode "api_key=$apikey" --data-urlencode "start=$start" --data-urlencode "end=$end"
