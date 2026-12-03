@echo off
setlocal

SET url=https://wh.route4me.com/modules/api/v5.0
SET apikey=11111111111111111111111111111111

curl -o get_route_custom_data_keys_RESPONSE.json -g -X GET -H "Accept: application/json" "%url%/routes/custom-data/keys?api_key=%apikey%"
exit /b %errorlevel%
