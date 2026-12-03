@echo off
setlocal
if not defined ROUTE4ME_API_KEY (echo Set ROUTE4ME_API_KEY 1>&2 & exit /b 1)
if not defined ROUTE4ME_ROUTE_ID (echo Set ROUTE4ME_ROUTE_ID 1>&2 & exit /b 1)
if not defined ROUTE4ME_ROUTE_NAME (echo Set ROUTE4ME_ROUTE_NAME 1>&2 & exit /b 1)

curl --fail --silent --show-error --request POST --header "Accept: application/json" --data-urlencode "route_name=%ROUTE4ME_ROUTE_NAME%" --data-urlencode "route_id=%ROUTE4ME_ROUTE_ID%" "https://api.route4me.com/actions/route/rename_route.php?api_key=%ROUTE4ME_API_KEY%&format=json"
exit /b %errorlevel%
