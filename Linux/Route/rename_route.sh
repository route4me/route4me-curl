#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"
: "${ROUTE4ME_ROUTE_ID:?Set ROUTE4ME_ROUTE_ID}"
: "${ROUTE4ME_ROUTE_NAME:?Set ROUTE4ME_ROUTE_NAME}"

curl --fail --silent --show-error --request POST --header "Accept: application/json" --data-urlencode "route_name=$ROUTE4ME_ROUTE_NAME" --data-urlencode "route_id=$ROUTE4ME_ROUTE_ID" "https://api.route4me.com/actions/route/rename_route.php?api_key=$ROUTE4ME_API_KEY&format=json"
