#!/bin/bash

# Replace the demo API key and customize the accompanying JSON filters before use.
url=https://wh.route4me.com/modules/api/v5.0/address-book/locations/clustering
apikey=11111111111111111111111111111111
script_dir=$(cd -- "${BASH_SOURCE[0]%/*}" && pwd)

curl -o get_locations_clustering_RESPONSE.json -X POST -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@$script_dir/get_locations_clustering_data.json" "$url?api_key=$apikey"
