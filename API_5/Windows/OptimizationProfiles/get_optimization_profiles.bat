@echo off
setlocal

SET base_url=https://wh.route4me.com/modules/api/v5.0
SET apikey=11111111111111111111111111111111

curl -o get_optimization_profiles_RESPONSE.json -g -X GET -H "Accept: application/json" "%base_url%/optimization-profiles/data-list?api_key=%apikey%"
exit /b %errorlevel%
