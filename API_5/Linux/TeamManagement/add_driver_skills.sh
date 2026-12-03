#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"
: "${ROUTE4ME_TEAM_USER_ID:?Set ROUTE4ME_TEAM_USER_ID}"
payload=${1:?Usage: bash add_driver_skills.sh PAYLOAD_JSON}

curl --fail --silent --show-error --request PATCH --header "Accept: application/json" \
  --header "Content-Type: application/json" --data-binary "@$payload" \
  "https://wh.route4me.com/modules/api/v5.0/team/users/$ROUTE4ME_TEAM_USER_ID?api_key=$ROUTE4ME_API_KEY"
