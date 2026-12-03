#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"
payload=${1:?Usage: bash lookup_route_for_new_destination.sh PAYLOAD_JSON}

curl --fail --silent --show-error --request POST --header "Accept: application/json" --header "Content-Type: application/json" --data-binary "@$payload" "https://wh.route4me.com/modules/api/v5.0/routes/lookup-for-new-destination?api_key=$ROUTE4ME_API_KEY"
