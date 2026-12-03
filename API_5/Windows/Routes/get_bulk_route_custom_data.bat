@ECHO OFF
SETLOCAL

SET url=https://wh.route4me.com/modules/api/v5.0/routes/custom-data/bulk
SET apikey=11111111111111111111111111111111

curl -o get_bulk_route_custom_data_RESPONSE.json -X POST -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@%~dp0get_bulk_route_custom_data_data.json" "%url%?api_key=%apikey%"
