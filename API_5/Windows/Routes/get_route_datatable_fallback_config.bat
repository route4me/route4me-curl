@ECHO OFF
SETLOCAL

SET url=https://wh.route4me.com/modules/api/v5.0/routes/fallback/datatable/config
SET apikey=11111111111111111111111111111111

curl -o get_route_datatable_fallback_config_RESPONSE.json -X GET -H "Accept: application/json" "%url%?api_key=%apikey%"
