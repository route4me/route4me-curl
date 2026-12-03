@echo off
setlocal
if not defined ROUTE4ME_API_KEY (echo Set ROUTE4ME_API_KEY 1>&2 & exit /b 1)
set "url=https://wh.route4me.com/modules/api/v5.0/facilities"
curl --fail --silent --show-error --request GET --header "Accept: application/json" "%url%?api_key=%ROUTE4ME_API_KEY%&page=1&per_page=10"
exit /b %errorlevel%

