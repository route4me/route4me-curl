@echo off
setlocal

SET url=https://wh.route4me.com/modules/api/v5.0/recurring-routes
SET apikey=11111111111111111111111111111111

curl -o create_master_route_RESPONSE.json -g -X POST -H "Accept: application/json" -H "Content-Type: application/json" -d "@%~dp0create_master_route_data.json" "%url%/master-routes?api_key=%apikey%"
exit /b %errorlevel%
