@echo off
setlocal

SET base_url=https://wh.route4me.com/modules/api/v5.0
SET apikey=11111111111111111111111111111111
SET route_id=11111111111111111111111111111111

curl -o get_route_status_history_RESPONSE.json -g -X GET -H "Accept: application/json" "%base_url%/route-status/%route_id%/history?api_key=%apikey%"
exit /b %errorlevel%
