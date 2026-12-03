@echo off
setlocal
if not defined ROUTE4ME_API_KEY (echo Set ROUTE4ME_API_KEY 1>&2 & exit /b 1)
if not defined ROUTE4ME_TERRITORY_JOB_ID (echo Set ROUTE4ME_TERRITORY_JOB_ID 1>&2 & exit /b 1)

curl --fail --silent --show-error --request GET --header "Accept: application/json" "https://wh.route4me.com/modules/api/v5.0/automatic-territories/job-tracker/result/%ROUTE4ME_TERRITORY_JOB_ID%?api_key=%ROUTE4ME_API_KEY%"
exit /b %errorlevel%
