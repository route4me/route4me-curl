#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"
payload=${1:?Usage: bash bulk_create_team_users.sh PAYLOAD_JSON}

curl --fail --silent --show-error --request POST --header "Accept: application/json" \
  --header "Content-Type: application/json" --data-binary "@$payload" \
  "https://wh.route4me.com/modules/api/v5.0/team/users/bulk-insert?api_key=$ROUTE4ME_API_KEY"
