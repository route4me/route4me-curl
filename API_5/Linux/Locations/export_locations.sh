#!/bin/bash

# Replace the demo API key and customize the accompanying JSON filters before use.
url=https://wh.route4me.com/modules/api/v5.0/address-book/locations/export
apikey=11111111111111111111111111111111
script_path=${BASH_SOURCE[0]}
[[ $script_path == /* ]] || script_path=./$script_path
script_dir=$(cd -- "${script_path%/*}/" && pwd)

curl -o export_locations_RESPONSE.json -D export_locations_HEADERS.txt -X POST -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@$script_dir/export_locations_data.json" "$url?api_key=$apikey"
