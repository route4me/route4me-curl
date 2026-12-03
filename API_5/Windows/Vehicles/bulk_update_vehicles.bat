@ECHO OFF
SETLOCAL

SET "apikey=11111111111111111111111111111111"
IF DEFINED ROUTE4ME_API_KEY SET "apikey=%ROUTE4ME_API_KEY%"
SET "payload=%~dp0bulk_update_vehicles_data.json"
IF NOT "%~1"=="" SET "payload=%~1"

REM Configure sample inputs as described in API_5/VehicleExamples.md.
curl --request POST "https://wh.route4me.com/modules/api/v5.0/vehicles/bulk/update?api_key=%apikey%" --header "Content-Type: application/json" --data-binary "@%payload%"
