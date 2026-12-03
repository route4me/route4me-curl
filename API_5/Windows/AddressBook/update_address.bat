@ECHO OFF
SETLOCAL

SET base_url=https://wh.route4me.com/modules/api/v5.0/address-book/addresses
SET apikey=11111111111111111111111111111111
SET address_id=4623361

curl -o update_address_RESPONSE.json -X PUT -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@%~dp0update_address_data.json" "%base_url%/%address_id%?api_key=%apikey%"
