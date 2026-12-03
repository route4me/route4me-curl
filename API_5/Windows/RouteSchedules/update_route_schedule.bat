@ECHO OFF
SETLOCAL

SET url=https://wh.route4me.com/modules/api/v5.0/recurring-routes/route-schedules
SET apikey=11111111111111111111111111111111
SET route_id=00000000000000000000000000000000

curl -o update_route_schedule_RESPONSE.json -X PUT -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@%~dp0update_route_schedule_data.json" "%url%/%route_id%?api_key=%apikey%"
