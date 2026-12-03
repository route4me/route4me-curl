#!/bin/bash

url=https://wh.route4me.com/modules/api/v5.0/routes
apikey=11111111111111111111111111111111
limit=10
offset=0

script_path=${BASH_SOURCE[0]}
case "$script_path" in */*) script_dir=${script_path%/*} ;; *) script_dir=. ;; esac
curl -o list_routes_RESPONSE.json -X POST -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@$script_dir/list_routes_data.json" "$url?api_key=$apikey&limit=$limit&offset=$offset"
