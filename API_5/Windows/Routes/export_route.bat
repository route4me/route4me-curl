@echo off
setlocal
if not defined ROUTE4ME_API_KEY (echo Set ROUTE4ME_API_KEY 1>&2 & exit /b 1)
if not defined ROUTE4ME_ROUTE_ID (echo Set ROUTE4ME_ROUTE_ID 1>&2 & exit /b 1)

set "url=https://wh.route4me.com/modules/api/v5.0/route-export/%ROUTE4ME_ROUTE_ID%/export?api_key=%ROUTE4ME_API_KEY%"
if defined ROUTE4ME_EXPORT_COLUMN (
  curl --fail --silent --show-error --request POST --output exported_route.csv --data-urlencode "format=csv" --data-urlencode "all_custom_fields=True" --data-urlencode "columns=%ROUTE4ME_EXPORT_COLUMN%" "%url%"
) else (
  curl --fail --silent --show-error --request POST --output exported_route.csv --data-urlencode "format=csv" --data-urlencode "all_custom_fields=True" "%url%"
)
exit /b %errorlevel%
