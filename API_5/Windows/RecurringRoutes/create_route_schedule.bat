@echo off
setlocal

SET url=https://wh.route4me.com/modules/api/v5.0/recurring-routes
SET apikey=11111111111111111111111111111111

curl -o create_route_schedule_RESPONSE.json -g -X POST -H "Accept: application/json" -H "Content-Type: application/json" -d "@%~dp0create_route_schedule_data.json" "%url%/route-schedules?api_key=%apikey%"
exit /b %errorlevel%
