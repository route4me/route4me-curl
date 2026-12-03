#!/bin/bash

url=https://wh.route4me.com/modules/api/v5.0/routes/fallback/paginate
apikey=11111111111111111111111111111111
page=1
per_page=10

curl -o list_routes_fallback_paginated_RESPONSE.json -X GET -H "Accept: application/json" "$url?api_key=$apikey&page=$page&per_page=$per_page"
