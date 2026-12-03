#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"
: "${ROUTE4ME_FACILITY_ID:?Set ROUTE4ME_FACILITY_ID}"
script_path=${BASH_SOURCE[0]}
[[ $script_path == /* ]] || script_path=./$script_path
script_dir=$(cd -- "${script_path%/*}/" && pwd)
url="https://wh.route4me.com/modules/api/v5.0/facilities/$ROUTE4ME_FACILITY_ID"
curl --fail --silent --show-error --request PUT --header "Accept: application/json" --header "Content-Type: application/json" --data-binary "@$script_dir/update_facility_data.json" "$url?api_key=$ROUTE4ME_API_KEY"

