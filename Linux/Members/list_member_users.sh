#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"

curl --fail --silent --show-error --get --header "Accept: application/json" --data-urlencode "api_key=$ROUTE4ME_API_KEY" --data-urlencode "limit=10" --data-urlencode "offset=0" "https://api.route4me.com/api/member/view_users.php"
