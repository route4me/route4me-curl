#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"

script_dir=${BASH_SOURCE[0]%/*}
payload=${1:-"$script_dir/geocoding_addresses_data.json"}
curl --fail --silent --show-error --request POST --header "Accept: application/json" \
  --header "Content-Type: application/json" --data-binary "@$payload" \
  "https://api.route4me.com/actions/upload/json-geocode.php?api_key=$ROUTE4ME_API_KEY"
