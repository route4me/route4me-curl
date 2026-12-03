@echo off
setlocal
if not defined ROUTE4ME_API_KEY (echo Set ROUTE4ME_API_KEY 1>&2 & exit /b 1)
if not defined ROUTE4ME_SESSION_GUID (echo Set ROUTE4ME_SESSION_GUID 1>&2 & exit /b 1)
if not defined ROUTE4ME_MEMBER_ID (echo Set ROUTE4ME_MEMBER_ID 1>&2 & exit /b 1)

curl --fail --silent --show-error --get --header "Accept: application/json" --data-urlencode "api_key=%ROUTE4ME_API_KEY%" --data-urlencode "format=json" --data-urlencode "session_guid=%ROUTE4ME_SESSION_GUID%" --data-urlencode "member_id=%ROUTE4ME_MEMBER_ID%" "https://api.route4me.com/datafeed/session/validate_session.php"
exit /b %errorlevel%
