#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"
payload=${1:?Usage: bash delete_legacy_member.sh PAYLOAD_JSON}

curl --fail --silent --show-error --request DELETE \
  --header "Accept: application/json" --header "Content-Type: application/json" \
  --data-binary "@$payload" \
  "https://www.route4me.com/api/member/view_users.php?api_key=$ROUTE4ME_API_KEY"
