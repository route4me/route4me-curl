#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"
: "${ROUTE4ME_ROUTE_ID:?Set ROUTE4ME_ROUTE_ID}"
: "${ROUTE4ME_DESTINATION_ID:?Set ROUTE4ME_DESTINATION_ID}"
payload=${1:?Usage: bash update_route_address_with_addresses.sh PAYLOAD_JSON}

curl --fail --silent --show-error --request PUT --header "Accept: application/json" --header "Content-Type: application/json" --data-binary "@$payload" "https://api.route4me.com/api.v4/address.php?api_key=$ROUTE4ME_API_KEY&route_id=$ROUTE4ME_ROUTE_ID&route_destination_id=$ROUTE4ME_DESTINATION_ID"
