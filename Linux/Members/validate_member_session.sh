#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"
: "${ROUTE4ME_SESSION_GUID:?Set ROUTE4ME_SESSION_GUID}"
: "${ROUTE4ME_MEMBER_ID:?Set ROUTE4ME_MEMBER_ID}"

curl --fail --silent --show-error --get --header "Accept: application/json" --data-urlencode "api_key=$ROUTE4ME_API_KEY" --data-urlencode "format=json" --data-urlencode "session_guid=$ROUTE4ME_SESSION_GUID" --data-urlencode "member_id=$ROUTE4ME_MEMBER_ID" "https://api.route4me.com/datafeed/session/validate_session.php"
