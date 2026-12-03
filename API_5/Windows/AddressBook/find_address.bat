@ECHO OFF
SETLOCAL

SET base_url=https://wh.route4me.com/modules/api/v5.0/address-book/addresses
SET apikey=11111111111111111111111111111111

curl -o find_address_RESPONSE.json -X GET -H "Accept: application/json" --get --data-urlencode "api_key=%apikey%" --data-urlencode "address_id=4623361" "%base_url%/show"
