@echo off
setlocal

SET base_url=https://wh.route4me.com/modules/api/v5.0
SET apikey=11111111111111111111111111111111
SET customer_id=11111111111111111111111111111111

curl -o get_customer_RESPONSE.json -g -X GET -H "Accept: application/json" "%base_url%/customers/%customer_id%?api_key=%apikey%"
exit /b %errorlevel%
