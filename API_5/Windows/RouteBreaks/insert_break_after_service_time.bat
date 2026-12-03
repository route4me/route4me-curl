@echo off
setlocal

SET url=https://wh.route4me.com/modules/api/v5.0/route-breaks
SET apikey=11111111111111111111111111111111

curl -o insert_break_after_service_time_RESPONSE.json -g -X POST -H "Accept: application/json" -H "Content-Type: application/json" -d "@%~dp0insert_break_after_service_time_data.json" "%url%?api_key=%apikey%"
exit /b %errorlevel%
