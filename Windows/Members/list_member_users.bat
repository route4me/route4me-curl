@echo off
setlocal
if not defined ROUTE4ME_API_KEY (echo Set ROUTE4ME_API_KEY 1>&2 & exit /b 1)

curl --fail --silent --show-error --get --header "Accept: application/json" --data-urlencode "api_key=%ROUTE4ME_API_KEY%" --data-urlencode "limit=10" --data-urlencode "offset=0" "https://api.route4me.com/api/member/view_users.php"
exit /b %errorlevel%
