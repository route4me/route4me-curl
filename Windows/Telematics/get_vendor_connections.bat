@echo off
setlocal
if not defined ROUTE4ME_TELEMATICS_TOKEN (echo Set ROUTE4ME_TELEMATICS_TOKEN 1>&2 & exit /b 1)

curl --fail --silent --show-error --get --header "Accept: application/json" --data-urlencode "api_token=%ROUTE4ME_TELEMATICS_TOKEN%" "https://telematics.route4me.com/api/vendors.php"
exit /b %errorlevel%
