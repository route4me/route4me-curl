@ECHO OFF
SETLOCAL

SET "apikey=11111111111111111111111111111111"
IF DEFINED ROUTE4ME_API_KEY SET "apikey=%ROUTE4ME_API_KEY%"
SET "license_plate=EXAMPLE 1"
IF DEFINED ROUTE4ME_LICENSE_PLATE SET "license_plate=%ROUTE4ME_LICENSE_PLATE%"

REM Configure sample inputs as described in API_5/VehicleExamples.md.
curl --get --request GET "https://wh.route4me.com/modules/api/v5.0/vehicles/license" --data-urlencode "api_key=%apikey%" --data-urlencode "vehicle_license_plate=%license_plate%"
