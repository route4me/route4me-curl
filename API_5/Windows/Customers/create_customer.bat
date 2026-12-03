@echo off
setlocal

SET base_url=https://wh.route4me.com/modules/api/v5.0
SET apikey=11111111111111111111111111111111

curl -o create_customer_RESPONSE.json -g -X POST -H "Accept: application/json" -H "Content-Type: application/json" -d "@%~dp0create_customer_data.json" "%base_url%/customers?api_key=%apikey%"
exit /b %errorlevel%
