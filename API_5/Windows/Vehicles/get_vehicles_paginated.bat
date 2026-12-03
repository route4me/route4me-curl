@ECHO OFF
SETLOCAL

SET "apikey=11111111111111111111111111111111"
IF DEFINED ROUTE4ME_API_KEY SET "apikey=%ROUTE4ME_API_KEY%"
SET "page=1"
IF DEFINED ROUTE4ME_PAGE SET "page=%ROUTE4ME_PAGE%"
SET "per_page=10"
IF DEFINED ROUTE4ME_PER_PAGE SET "per_page=%ROUTE4ME_PER_PAGE%"
SET "show=active"
IF DEFINED ROUTE4ME_VEHICLE_STATE SET "show=%ROUTE4ME_VEHICLE_STATE%"

REM Configure sample inputs as described in API_5/VehicleExamples.md.
curl --get --request GET "https://wh.route4me.com/modules/api/v5.0/vehicles/paginate" --data-urlencode "api_key=%apikey%" --data-urlencode "page=%page%" --data-urlencode "per_page=%per_page%" --data-urlencode "show=%show%"
