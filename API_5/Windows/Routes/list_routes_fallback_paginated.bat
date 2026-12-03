@ECHO OFF
SETLOCAL

SET url=https://wh.route4me.com/modules/api/v5.0/routes/fallback/paginate
SET apikey=11111111111111111111111111111111
SET page=1
SET per_page=10

curl -o list_routes_fallback_paginated_RESPONSE.json -X GET -H "Accept: application/json" "%url%?api_key=%apikey%&page=%page%&per_page=%per_page%"
