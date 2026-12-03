@echo off
setlocal
if not defined ROUTE4ME_API_KEY (echo Set ROUTE4ME_API_KEY 1>&2 & exit /b 1)
if not defined ROUTE4ME_TEAM_USER_ID (echo Set ROUTE4ME_TEAM_USER_ID 1>&2 & exit /b 1)

curl --fail --silent --show-error --request DELETE --header "Accept: application/json" "https://wh.route4me.com/modules/api/v5.0/team/users/%ROUTE4ME_TEAM_USER_ID%?api_key=%ROUTE4ME_API_KEY%"
exit /b %errorlevel%
