@ECHO OFF
SETLOCAL

SET base_url=https://wh.route4me.com/modules/api/v5.0/address-book/addresses
SET apikey=11111111111111111111111111111111

curl -o export_addresses_by_ids_RESPONSE.json -X POST -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@%~dp0export_addresses_by_ids_data.json" "%base_url%/export?api_key=%apikey%"
