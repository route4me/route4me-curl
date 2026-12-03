@ECHO OFF
SETLOCAL

SET "apikey=11111111111111111111111111111111"
IF DEFINED ROUTE4ME_API_KEY SET "apikey=%ROUTE4ME_API_KEY%"
SET "vehicle_id=00000000000000000000000000000000"
IF DEFINED ROUTE4ME_VEHICLE_ID SET "vehicle_id=%ROUTE4ME_VEHICLE_ID%"
SET "start=2026-01-01"
IF DEFINED ROUTE4ME_TRACK_START SET "start=%ROUTE4ME_TRACK_START%"
SET "end=2026-01-02"
IF DEFINED ROUTE4ME_TRACK_END SET "end=%ROUTE4ME_TRACK_END%"

REM Configure sample inputs as described in API_5/VehicleExamples.md.
curl --get --request GET "https://wh.route4me.com/modules/api/v5.0/vehicles/%vehicle_id%/track" --data-urlencode "api_key=%apikey%" --data-urlencode "start=%start%" --data-urlencode "end=%end%"
