#!/bin/bash

apikey=${ROUTE4ME_API_KEY:-11111111111111111111111111111111}
page=${ROUTE4ME_PAGE:-"1"}
per_page=${ROUTE4ME_PER_PAGE:-"10"}
show=${ROUTE4ME_VEHICLE_STATE:-"active"}

# Configure sample inputs as described in API_5/VehicleExamples.md.
curl --get --request GET "https://wh.route4me.com/modules/api/v5.0/vehicles/paginate" --data-urlencode "api_key=$apikey" --data-urlencode "page=$page" --data-urlencode "per_page=$per_page" --data-urlencode "show=$show"
