#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"
: "${ROUTE4ME_ROUTE_ID:?Set ROUTE4ME_ROUTE_ID}"
: "${ROUTE4ME_DESTINATION_ID:?Set ROUTE4ME_DESTINATION_ID}"

curl --fail --silent --show-error --request DELETE --header "Accept: application/json" "https://api.route4me.com/api.v4/route.php?api_key=$ROUTE4ME_API_KEY&route_id=$ROUTE4ME_ROUTE_ID&route_destination_id=$ROUTE4ME_DESTINATION_ID&format=json"
