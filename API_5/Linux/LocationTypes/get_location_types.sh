#!/bin/bash

# Replace the demo API key and example location type ID before use.
url=https://wh.route4me.com/modules/api/v5.0/address-book/locations/types
apikey=11111111111111111111111111111111

curl -o get_location_types_RESPONSE.json -X GET -H "Accept: application/json" "$url?api_key=$apikey"
