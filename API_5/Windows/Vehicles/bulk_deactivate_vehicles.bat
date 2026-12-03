@ECHO OFF
SETLOCAL

SET "apikey=11111111111111111111111111111111"
IF DEFINED ROUTE4ME_API_KEY SET "apikey=%ROUTE4ME_API_KEY%"
SET "vehicle_id=00000000000000000000000000000000"
IF DEFINED ROUTE4ME_VEHICLE_ID SET "vehicle_id=%ROUTE4ME_VEHICLE_ID%"
SET "second_vehicle_id=11111111111111111111111111111111"
IF DEFINED ROUTE4ME_SECOND_VEHICLE_ID SET "second_vehicle_id=%ROUTE4ME_SECOND_VEHICLE_ID%"

REM Configure sample inputs as described in API_5/VehicleExamples.md.
curl --get --request POST "https://wh.route4me.com/modules/api/v5.0/vehicles/bulk/deactivate" --data-urlencode "api_key=%apikey%" --data-urlencode "vehicle_ids[0]=%vehicle_id%" --data-urlencode "vehicle_ids[1]=%second_vehicle_id%"
