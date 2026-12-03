#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"
url="https://wh.route4me.com/modules/api/v5.0/facilities/types"
curl --fail --silent --show-error --request GET --header "Accept: application/json" "$url?api_key=$ROUTE4ME_API_KEY"

