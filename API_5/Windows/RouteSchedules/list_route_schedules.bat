@ECHO OFF
SETLOCAL

SET url=https://wh.route4me.com/modules/api/v5.0/recurring-routes/route-schedules
SET apikey=11111111111111111111111111111111

curl -o list_route_schedules_RESPONSE.json -X GET -H "Accept: application/json" "%url%?api_key=%apikey%"
