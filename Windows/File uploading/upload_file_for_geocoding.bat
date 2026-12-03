@echo off
setlocal
if not defined ROUTE4ME_API_KEY (echo Set ROUTE4ME_API_KEY 1>&2 & exit /b 1)
if not defined ROUTE4ME_UPLOAD_ID (echo Set ROUTE4ME_UPLOAD_ID 1>&2 & exit /b 1)
if not defined ROUTE4ME_UPLOAD_FILE (echo Set ROUTE4ME_UPLOAD_FILE 1>&2 & exit /b 1)
curl --fail --silent --show-error --request POST --header "Accept: application/json" --form "strFilename=@%ROUTE4ME_UPLOAD_FILE%" "https://api.route4me.com/actions/upload/csv-xls-geocode.php?api_key=%ROUTE4ME_API_KEY%&strUploadID=%ROUTE4ME_UPLOAD_ID%"
exit /b %errorlevel%
