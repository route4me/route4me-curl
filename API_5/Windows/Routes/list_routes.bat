@ECHO OFF
SETLOCAL

SET url=https://wh.route4me.com/modules/api/v5.0/routes
SET apikey=11111111111111111111111111111111
SET limit=10
SET offset=0

curl -o list_routes_RESPONSE.json -X POST -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@%~dp0list_routes_data.json" "%url%?api_key=%apikey%&limit=%limit%&offset=%offset%"
