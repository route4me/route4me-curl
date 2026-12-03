@echo off
setlocal

SET url=https://wh.route4me.com/modules/api/v5.0
SET apikey=11111111111111111111111111111111
SET "columns_configurator_key=route_columns_config_key"

curl -o get_destination_columns_RESPONSE.json -g -X GET -H "Accept: application/json" --get --data-urlencode "columns_configurator_key=%columns_configurator_key%" "%url%/route-destinations/columns?api_key=%apikey%"
exit /b %errorlevel%
