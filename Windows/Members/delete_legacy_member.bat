@echo off
setlocal
if not defined ROUTE4ME_API_KEY (echo Set ROUTE4ME_API_KEY 1>&2 & exit /b 1)
if "%~1"=="" (echo Usage: delete_legacy_member.bat PAYLOAD_JSON 1>&2 & exit /b 1)

curl --fail --silent --show-error --request DELETE --header "Accept: application/json" --header "Content-Type: application/json" --data-binary "@%~1" "https://www.route4me.com/api/member/view_users.php?api_key=%ROUTE4ME_API_KEY%"
exit /b %errorlevel%
