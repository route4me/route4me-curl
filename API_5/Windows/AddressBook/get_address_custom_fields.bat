@ECHO OFF
SETLOCAL

SET base_url=https://wh.route4me.com/modules/api/v5.0/address-book/addresses
SET apikey=11111111111111111111111111111111

curl -o get_address_custom_fields_RESPONSE.json -X GET -H "Accept: application/json" --get --data-urlencode "api_key=%apikey%" "%base_url%/custom-fields"
