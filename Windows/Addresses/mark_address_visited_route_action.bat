@echo off
setlocal
if not defined ROUTE4ME_API_KEY (echo Set ROUTE4ME_API_KEY 1>&2 & exit /b 1)
if not defined ROUTE4ME_ROUTE_ID (echo Set ROUTE4ME_ROUTE_ID 1>&2 & exit /b 1)
if not defined ROUTE4ME_DESTINATION_ID (echo Set ROUTE4ME_DESTINATION_ID 1>&2 & exit /b 1)
if not defined ROUTE4ME_MEMBER_ID (echo Set ROUTE4ME_MEMBER_ID 1>&2 & exit /b 1)

curl --fail --silent --show-error --request PUT --header "Accept: application/json" "https://api.route4me.com/api/route/mark_address_visited.php?api_key=%ROUTE4ME_API_KEY%&route_id=%ROUTE4ME_ROUTE_ID%&address_id=%ROUTE4ME_DESTINATION_ID%&member_id=%ROUTE4ME_MEMBER_ID%&is_visited=true&format=json"
exit /b %errorlevel%
