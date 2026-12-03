@echo off
setlocal

SET url=https://wh.route4me.com/modules/api/v5.0/recurring-routes
SET apikey=11111111111111111111111111111111
SET route_id=11111111111111111111111111111111
SET start_date=2030-01-01
SET end_date=2030-01-31

curl -o get_route_schedule_preview_RESPONSE.json -g -X GET -H "Accept: application/json" --get --data-urlencode "start=%start_date%" --data-urlencode "end=%end_date%" "%url%/route-schedules/%route_id%/preview?api_key=%apikey%"
exit /b %errorlevel%
