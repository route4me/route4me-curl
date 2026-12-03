@echo off
setlocal
if not defined ROUTE4ME_API_KEY (echo Set ROUTE4ME_API_KEY 1>&2 & exit /b 1)
set "payload=%~1"
if not defined payload set "payload=%~dp0geocoding_addresses_data.json"
curl --fail --silent --show-error --request POST --header "Accept: application/json" --header "Content-Type: application/json" --data-binary "@%payload%" "https://api.route4me.com/actions/upload/json-geocode.php?api_key=%ROUTE4ME_API_KEY%"
exit /b %errorlevel%
