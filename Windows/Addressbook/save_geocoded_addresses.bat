@ECHO OFF
SETLOCAL

SET apikey=11111111111111111111111111111111
SET url=https://api.route4me.com/api/address_book/save_geocoded.php

curl -o save_geocoded_addresses_RESPONSE.json -X POST -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@%~dp0save_geocoded_addresses_data.json" "%url%?api_key=%apikey%"
