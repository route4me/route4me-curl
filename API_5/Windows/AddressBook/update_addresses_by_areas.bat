@ECHO OFF
SETLOCAL

SET base_url=https://wh.route4me.com/modules/api/v5.0/address-book/addresses
SET apikey=11111111111111111111111111111111

curl -o update_addresses_by_areas_RESPONSE.json -X PUT -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@%~dp0update_addresses_by_areas_data.json" "%base_url%/update-by-areas?api_key=%apikey%"
