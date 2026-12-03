#!/bin/bash

# Replace the demo API key and the sample values in the accompanying JSON file.
url=https://wh.route4me.com/modules/api/v5.0/address-barcodes
apikey=11111111111111111111111111111111
script_path=${BASH_SOURCE[0]}
[[ $script_path == /* ]] || script_path=./$script_path
script_dir=$(cd -- "${script_path%/*}/" && pwd)

curl -o save_address_barcodes_RESPONSE.json -X POST -H "Content-Type: application/json" --data-binary "@$script_dir/save_address_barcodes_data.json" "$url?api_key=$apikey"
