#!/bin/bash

# Replace the demo API key and sample route/destination IDs with your own.
# This requests the first page; use the response cursor for subsequent pages.
url=https://wh.route4me.com/modules/api/v5.0/address-barcodes
apikey=11111111111111111111111111111111
route_id=00000000000000000000000000000000
route_destination_id=1
limit=10

curl -o get_address_barcodes_RESPONSE.json --get --data-urlencode "api_key=$apikey" --data-urlencode "route_id=$route_id" --data-urlencode "route_destination_id=$route_destination_id" --data-urlencode "limit=$limit" "$url"
