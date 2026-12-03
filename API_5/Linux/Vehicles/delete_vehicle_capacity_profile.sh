#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"
: "${ROUTE4ME_VEHICLE_CAPACITY_PROFILE_ID:?Set ROUTE4ME_VEHICLE_CAPACITY_PROFILE_ID}"

curl --fail --silent --show-error --request DELETE --header "Accept: application/json" \
  "https://wh.route4me.com/modules/api/v5.0/vehicle-capacity-profiles/$ROUTE4ME_VEHICLE_CAPACITY_PROFILE_ID?api_key=$ROUTE4ME_API_KEY"
