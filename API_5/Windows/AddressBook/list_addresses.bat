@ECHO OFF
SETLOCAL

SET base_url=https://wh.route4me.com/modules/api/v5.0/address-book/addresses
SET apikey=11111111111111111111111111111111

curl -o list_addresses_RESPONSE.json -X GET -H "Accept: application/json" --get --data-urlencode "api_key=%apikey%" --data-urlencode "offset=0" --data-urlencode "limit=10" --data-urlencode "display=all" "%base_url%/index/all"
