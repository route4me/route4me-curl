@echo off
setlocal

SET base_url=https://wh.route4me.com/modules/api/v5.0
SET apikey=11111111111111111111111111111111

curl -o delete_optimization_profile_entities_RESPONSE.json -g -X POST -H "Accept: application/json" -H "Content-Type: application/json" -d "@%~dp0delete_optimization_profile_entities_data.json" "%base_url%/optimization-profiles/delete-entities?api_key=%apikey%"
exit /b %errorlevel%
