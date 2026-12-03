#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"

curl --fail --silent --show-error --request GET --header "Accept: application/json" \
  "https://wh.route4me.com/modules/api/v5.0/vehicle-capacity-profiles?api_key=$ROUTE4ME_API_KEY"
