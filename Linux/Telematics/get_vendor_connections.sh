#!/bin/bash
set -eu
: "${ROUTE4ME_TELEMATICS_TOKEN:?Set ROUTE4ME_TELEMATICS_TOKEN}"

curl --fail --silent --show-error --get --header "Accept: application/json" \
  --data-urlencode "api_token=$ROUTE4ME_TELEMATICS_TOKEN" \
  "https://telematics.route4me.com/api/vendors.php"
