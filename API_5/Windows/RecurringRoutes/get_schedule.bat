@echo off
setlocal

SET url=https://wh.route4me.com/modules/api/v5.0/recurring-routes
SET apikey=11111111111111111111111111111111
SET schedule_id=22222222222222222222222222222222

curl -o get_schedule_RESPONSE.json -g -X GET -H "Accept: application/json" "%url%/schedules/%schedule_id%?api_key=%apikey%"
exit /b %errorlevel%
