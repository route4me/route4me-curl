@ECHO OFF
SETLOCAL DisableDelayedExpansion
IF NOT DEFINED ROUTE4ME_API_KEY (
  ECHO Set ROUTE4ME_API_KEY
  EXIT /B 1
)

SET "page=1"
IF DEFINED ROUTE4ME_PAGE SET "page=%ROUTE4ME_PAGE%"
SET "per_page=10"
IF DEFINED ROUTE4ME_PER_PAGE SET "per_page=%ROUTE4ME_PER_PAGE%"

IF DEFINED ROUTE4ME_CONNECTION_TOKEN (
  curl --get --request GET --header "Accept: application/json" ^
    --data-urlencode "api_key=%ROUTE4ME_API_KEY%" ^
    --data-urlencode "page=%page%" ^
    --data-urlencode "per_page=%per_page%" ^
    --data-urlencode "connection_token=%ROUTE4ME_CONNECTION_TOKEN%" ^
    "https://wh.route4me.com/modules/api/v5.0/telematics/connections"
) ELSE (
  curl --get --request GET --header "Accept: application/json" ^
    --data-urlencode "api_key=%ROUTE4ME_API_KEY%" ^
    --data-urlencode "page=%page%" ^
    --data-urlencode "per_page=%per_page%" ^
    "https://wh.route4me.com/modules/api/v5.0/telematics/connections"
)
