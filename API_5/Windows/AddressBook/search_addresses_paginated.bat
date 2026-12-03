@ECHO OFF
SETLOCAL

SET base_url=https://wh.route4me.com/modules/api/v5.0/address-book/addresses
SET apikey=11111111111111111111111111111111

curl -o search_addresses_paginated_RESPONSE.json -X POST -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@%~dp0search_addresses_paginated_data.json" "%base_url%/index/pagination?api_key=%apikey%"
