#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"
: "${ROUTE4ME_ROUTE_ID:?Set ROUTE4ME_ROUTE_ID}"

url="https://wh.route4me.com/modules/api/v5.0/route-export/$ROUTE4ME_ROUTE_ID/export?api_key=$ROUTE4ME_API_KEY"
options=(--data-urlencode "format=csv" --data-urlencode "all_custom_fields=True")
if [[ -n ${ROUTE4ME_EXPORT_COLUMN:-} ]]; then
  options+=(--data-urlencode "columns=$ROUTE4ME_EXPORT_COLUMN")
fi
curl --fail --silent --show-error --request POST --output exported_route.csv "${options[@]}" "$url"
