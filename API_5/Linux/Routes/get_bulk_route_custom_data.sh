#!/bin/bash

url=https://wh.route4me.com/modules/api/v5.0/routes/custom-data/bulk
apikey=11111111111111111111111111111111

script_path=${BASH_SOURCE[0]}
case "$script_path" in */*) script_dir=${script_path%/*} ;; *) script_dir=. ;; esac
curl -o get_bulk_route_custom_data_RESPONSE.json -X POST -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@$script_dir/get_bulk_route_custom_data_data.json" "$url?api_key=$apikey"
