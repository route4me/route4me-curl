@echo off
setlocal
if not defined ROUTE4ME_API_KEY (echo Set ROUTE4ME_API_KEY 1>&2 & exit /b 1)
if "%~1"=="" (echo Usage: batch_update_orders_by_filter.bat PAYLOAD_JSON 1>&2 & exit /b 1)

curl --fail --silent --show-error --request PUT --header "Accept: application/json" --header "Content-Type: application/json" --data-binary "@%~1" "https://wh.route4me.com/modules/api/v5.0/orders-platform/batch-update/filter?api_key=%ROUTE4ME_API_KEY%"
exit /b %errorlevel%
