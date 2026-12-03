@echo off
setlocal
if not defined ROUTE4ME_API_KEY (echo Set ROUTE4ME_API_KEY 1>&2 & exit /b 1)
if not defined ROUTE4ME_FACILITY_TYPE_ID (echo Set ROUTE4ME_FACILITY_TYPE_ID 1>&2 & exit /b 1)
set "url=https://wh.route4me.com/modules/api/v5.0/facilities/types/%ROUTE4ME_FACILITY_TYPE_ID%"
curl --fail --silent --show-error --request GET --header "Accept: application/json" "%url%?api_key=%ROUTE4ME_API_KEY%"
exit /b %errorlevel%

