@ECHO OFF
SETLOCAL

SET url=https://wh.route4me.com/modules/api/v5.0/recurring-routes/route-schedules
SET apikey=11111111111111111111111111111111
SET route_id=00000000000000000000000000000000

curl -o delete_route_schedule_items_RESPONSE.json -X DELETE -H "Accept: application/json" "%url%/%route_id%/items?api_key=%apikey%"
