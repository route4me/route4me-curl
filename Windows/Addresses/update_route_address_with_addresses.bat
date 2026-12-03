@echo off
setlocal
if not defined ROUTE4ME_API_KEY (echo Set ROUTE4ME_API_KEY 1>&2 & exit /b 1)
if not defined ROUTE4ME_ROUTE_ID (echo Set ROUTE4ME_ROUTE_ID 1>&2 & exit /b 1)
if not defined ROUTE4ME_DESTINATION_ID (echo Set ROUTE4ME_DESTINATION_ID 1>&2 & exit /b 1)
if "%~1"=="" (echo Usage: update_route_address_with_addresses.bat PAYLOAD_JSON 1>&2 & exit /b 1)

curl --fail --silent --show-error --request PUT --header "Accept: application/json" --header "Content-Type: application/json" --data-binary "@%~1" "https://api.route4me.com/api.v4/address.php?api_key=%ROUTE4ME_API_KEY%&route_id=%ROUTE4ME_ROUTE_ID%&route_destination_id=%ROUTE4ME_DESTINATION_ID%"
exit /b %errorlevel%
