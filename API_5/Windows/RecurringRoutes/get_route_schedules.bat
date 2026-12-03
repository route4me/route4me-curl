@echo off
setlocal

SET url=https://wh.route4me.com/modules/api/v5.0/recurring-routes
SET apikey=11111111111111111111111111111111

curl -o get_route_schedules_RESPONSE.json -g -X GET -H "Accept: application/json" "%url%/route-schedules?api_key=%apikey%"
exit /b %errorlevel%
