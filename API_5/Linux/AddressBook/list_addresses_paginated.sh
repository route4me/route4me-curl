#!/bin/bash

base_url=https://wh.route4me.com/modules/api/v5.0/address-book/addresses
apikey=11111111111111111111111111111111

curl -o list_addresses_paginated_RESPONSE.json -X GET -H "Accept: application/json" --get --data-urlencode "api_key=$apikey" --data-urlencode "page=1" --data-urlencode "per_page=10" --data-urlencode "display=all" "$base_url/index/pagination"
