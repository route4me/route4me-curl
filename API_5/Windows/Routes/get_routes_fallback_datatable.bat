@echo off
setlocal

SET url=https://wh.route4me.com/modules/api/v5.0/routes/fallback/datatable
SET apikey=11111111111111111111111111111111

curl -o get_routes_fallback_datatable_RESPONSE.json -g -X POST -H "Accept: application/json" -H "Content-Type: application/json" -d "@%~dp0get_routes_fallback_datatable_data.json" "%url%?api_key=%apikey%"
exit /b %errorlevel%
