@ECHO OFF
SETLOCAL

SET url=https://wh.route4me.com/modules/api/v5.0/recurring-routes/route-schedules
SET apikey=11111111111111111111111111111111
SET route_ids=00000000000000000000000000000000 11111111111111111111111111111111

REM Send one established route-schedule deletion request per route ID.
FOR %%R IN (%route_ids%) DO (
    curl -o "delete_route_schedule_%%R_RESPONSE.json" -X DELETE -H "Accept: application/json" "%url%/%%R?api_key=%apikey%"
)
