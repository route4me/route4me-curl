#!/bin/bash

# Replace the demo API key and example location type ID before use.
url=https://wh.route4me.com/modules/api/v5.0/address-book/locations/types
apikey=11111111111111111111111111111111
location_type_id=example-location-type-id
script_path=${BASH_SOURCE[0]}
[[ $script_path == /* ]] || script_path=./$script_path
script_dir=$(cd -- "${script_path%/*}/" && pwd)

curl -o update_location_type_RESPONSE.json -X PUT -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@$script_dir/update_location_type_data.json" "$url/$location_type_id?api_key=$apikey"
