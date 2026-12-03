@echo off
setlocal

SET base_url=https://wh.route4me.com/modules/api/v5.0
SET apikey=11111111111111111111111111111111
SET profile_id=00000000-0000-0000-0000-000000000001

curl -o update_optimization_profile_RESPONSE.json -g -X PUT -H "Accept: application/json" -H "Content-Type: application/json" -d "@%~dp0update_optimization_profile_data.json" "%base_url%/optimization-profiles/%profile_id%?api_key=%apikey%"
exit /b %errorlevel%
