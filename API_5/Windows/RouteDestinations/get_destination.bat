@echo off
setlocal

SET url=https://wh.route4me.com/modules/api/v5.0
SET apikey=11111111111111111111111111111111
SET "destination_id=12345"

curl -o get_destination_RESPONSE.json -g -X GET -H "Accept: application/json" "%url%/route-destinations/%destination_id%?api_key=%apikey%"
exit /b %errorlevel%
