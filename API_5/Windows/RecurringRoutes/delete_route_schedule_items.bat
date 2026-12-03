@echo off
setlocal

SET url=https://wh.route4me.com/modules/api/v5.0/recurring-routes
SET apikey=11111111111111111111111111111111
SET route_id=11111111111111111111111111111111

curl -o delete_route_schedule_items_RESPONSE.json -g -X DELETE -H "Accept: application/json" "%url%/route-schedules/%route_id%/items?api_key=%apikey%"
exit /b %errorlevel%
