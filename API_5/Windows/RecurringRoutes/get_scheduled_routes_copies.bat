@echo off
setlocal

SET url=https://wh.route4me.com/modules/api/v5.0/recurring-routes
SET apikey=11111111111111111111111111111111

curl -o get_scheduled_routes_copies_RESPONSE.json -g -X POST -H "Accept: application/json" -H "Content-Type: application/json" -d "@%~dp0get_scheduled_routes_copies_data.json" "%url%/scheduled-routes/get-copies?api_key=%apikey%"
exit /b %errorlevel%
