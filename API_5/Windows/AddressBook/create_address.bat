@ECHO OFF
SETLOCAL

SET "url=https://wh.route4me.com/modules/api/v5.0/address-book/addresses"
SET "apikey=11111111111111111111111111111111"
IF DEFINED ROUTE4ME_API_KEY SET "apikey=%ROUTE4ME_API_KEY%"
SET "payload=%~dp0create_address_data.json"
IF NOT "%~1"=="" SET "payload=%~1"

curl -o create_address_RESPONSE.json --request POST --header "Content-Type: application/json" --header "Accept: application/json" --data-binary "@%payload%" "%url%?api_key=%apikey%"
