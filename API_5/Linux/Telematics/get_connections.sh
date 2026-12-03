#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"

page=${ROUTE4ME_PAGE:-1}
per_page=${ROUTE4ME_PER_PAGE:-10}
query=(--data-urlencode "api_key=$ROUTE4ME_API_KEY"
       --data-urlencode "page=$page"
       --data-urlencode "per_page=$per_page")
if [[ -n "${ROUTE4ME_CONNECTION_TOKEN:-}" ]]; then
    query+=(--data-urlencode "connection_token=$ROUTE4ME_CONNECTION_TOKEN")
fi

curl --get --request GET --header "Accept: application/json" "${query[@]}" \
  "https://wh.route4me.com/modules/api/v5.0/telematics/connections"
