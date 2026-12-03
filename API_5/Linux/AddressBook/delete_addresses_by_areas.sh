#!/bin/bash

base_url=https://wh.route4me.com/modules/api/v5.0/address-book/addresses
apikey=11111111111111111111111111111111

script_path=${BASH_SOURCE[0]}
case "$script_path" in */*) script_dir=${script_path%/*} ;; *) script_dir=. ;; esac
curl -o delete_addresses_by_areas_RESPONSE.json -X DELETE -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@$script_dir/delete_addresses_by_areas_data.json" "$base_url/delete-by-areas?api_key=$apikey"
