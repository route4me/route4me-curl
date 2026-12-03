#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"
payload=${1:?Usage: bash batch_update_orders_by_filter.sh PAYLOAD_JSON}

curl --fail --silent --show-error --request PUT --header "Accept: application/json" \
  --header "Content-Type: application/json" --data-binary "@$payload" \
  "https://wh.route4me.com/modules/api/v5.0/orders-platform/batch-update/filter?api_key=$ROUTE4ME_API_KEY"
