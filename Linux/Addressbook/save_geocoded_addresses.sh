#!/bin/bash

apikey=11111111111111111111111111111111
url=https://api.route4me.com/api/address_book/save_geocoded.php

script_path=${BASH_SOURCE[0]}
case "$script_path" in */*) script_dir=${script_path%/*} ;; *) script_dir=. ;; esac
curl -o save_geocoded_addresses_RESPONSE.json -X POST -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@$script_dir/save_geocoded_addresses_data.json" "$url?api_key=$apikey"
