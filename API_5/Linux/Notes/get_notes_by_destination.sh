#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"
: "${ROUTE4ME_DESTINATION_ID:?Set ROUTE4ME_DESTINATION_ID}"

curl --fail --silent --show-error --request GET --header "Accept: application/json" \
  "https://wh.route4me.com/modules/api/v5.0/notes/destination/$ROUTE4ME_DESTINATION_ID?api_key=$ROUTE4ME_API_KEY&page=1&per_page=10"
