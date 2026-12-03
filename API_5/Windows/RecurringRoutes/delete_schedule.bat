@echo off
setlocal

SET url=https://wh.route4me.com/modules/api/v5.0/recurring-routes
SET apikey=11111111111111111111111111111111
SET schedule_id=22222222222222222222222222222222
SET with_routes=false

curl -o delete_schedule_RESPONSE.json -g -X DELETE -H "Accept: application/json" "%url%/schedules/%schedule_id%?api_key=%apikey%&with_routes=%with_routes%"
exit /b %errorlevel%
