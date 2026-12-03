@echo off
setlocal
if not defined ROUTE4ME_API_KEY (echo Set ROUTE4ME_API_KEY 1>&2 & exit /b 1)
if not defined ROUTE4ME_DESTINATION_ID (echo Set ROUTE4ME_DESTINATION_ID 1>&2 & exit /b 1)

curl --fail --silent --show-error --request GET --header "Accept: application/json" "https://wh.route4me.com/modules/api/v5.0/notes/destination/%ROUTE4ME_DESTINATION_ID%?api_key=%ROUTE4ME_API_KEY%&page=1&per_page=10"
exit /b %errorlevel%
