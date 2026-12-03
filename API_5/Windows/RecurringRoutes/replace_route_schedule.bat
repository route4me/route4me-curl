@echo off
setlocal

SET url=https://wh.route4me.com/modules/api/v5.0/recurring-routes
SET apikey=11111111111111111111111111111111
SET route_id=11111111111111111111111111111111

curl -o replace_route_schedule_RESPONSE.json -g -X PUT -H "Accept: application/json" -H "Content-Type: application/json" -d "@%~dp0replace_route_schedule_data.json" "%url%/route-schedules/replace/%route_id%?api_key=%apikey%"
exit /b %errorlevel%
