#!/bin/bash

url=https://wh.route4me.com/modules/api/v5.0/address-book/addresses
apikey=${ROUTE4ME_API_KEY:-11111111111111111111111111111111}
script_path=${BASH_SOURCE[0]}
case "$script_path" in */*) script_dir=${script_path%/*} ;; *) script_dir=. ;; esac
payload=${1:-"$script_dir/create_address_data.json"}

curl -o create_address_RESPONSE.json --request POST --header "Content-Type: application/json" --header "Accept: application/json" --data-binary "@$payload" "$url?api_key=$apikey"
