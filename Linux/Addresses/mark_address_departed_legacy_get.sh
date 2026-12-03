#!/bin/bash

url=https://api.route4me.com/api/route/mark_address_departed.php
apikey=11111111111111111111111111111111
route_id=00000000000000000000000000000000
address_id=123456789
is_departed=1

curl -o mark_address_departed_legacy_get_RESPONSE.json -X GET -H "Accept: application/json" "$url?api_key=$apikey&route_id=$route_id&address_id=$address_id&is_departed=$is_departed"
