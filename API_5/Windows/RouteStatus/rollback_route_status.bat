@echo off
setlocal

SET base_url=https://wh.route4me.com/modules/api/v5.0
SET apikey=11111111111111111111111111111111
SET route_id=11111111111111111111111111111111

curl -o rollback_route_status_RESPONSE.json -g -X GET -H "Accept: application/json" "%base_url%/route-status/%route_id%/rollback?api_key=%apikey%"
exit /b %errorlevel%
