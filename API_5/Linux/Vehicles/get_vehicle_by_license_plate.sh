#!/bin/bash

apikey=${ROUTE4ME_API_KEY:-11111111111111111111111111111111}
license_plate=${ROUTE4ME_LICENSE_PLATE:-"EXAMPLE 1"}

# Configure sample inputs as described in API_5/VehicleExamples.md.
curl --get --request GET "https://wh.route4me.com/modules/api/v5.0/vehicles/license" --data-urlencode "api_key=$apikey" --data-urlencode "vehicle_license_plate=$license_plate"
