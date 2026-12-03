@echo off
setlocal

SET url=https://wh.route4me.com/modules/api/v5.0
SET apikey=11111111111111111111111111111111

curl -o get_destination_sequence_RESPONSE.json -g -X POST -H "Accept: application/json" -H "Content-Type: application/json" -d "@%~dp0get_destination_sequence_data.json" "%url%/route-destinations/sequence?api_key=%apikey%"
exit /b %errorlevel%
