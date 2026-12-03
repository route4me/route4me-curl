@echo off
setlocal

SET url=https://wh.route4me.com/modules/api/v5.0
SET apikey=11111111111111111111111111111111
SET "label_code=BOX 123 & fragile"

curl -o get_destination_by_label_code_RESPONSE.json -g -X GET -H "Accept: application/json" --get --data-urlencode "label_code=%label_code%" "%url%/route-destinations/sorting?api_key=%apikey%"
exit /b %errorlevel%
