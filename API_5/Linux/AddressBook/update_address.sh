#!/bin/bash

base_url=https://wh.route4me.com/modules/api/v5.0/address-book/addresses
apikey=11111111111111111111111111111111
address_id=4623361

script_path=${BASH_SOURCE[0]}
case "$script_path" in */*) script_dir=${script_path%/*} ;; *) script_dir=. ;; esac
curl -o update_address_RESPONSE.json -X PUT -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@$script_dir/update_address_data.json" "$base_url/$address_id?api_key=$apikey"
