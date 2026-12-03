@echo off
setlocal

SET url=https://api.route4me.com/api.v4/optimization_problem.php
SET apikey=11111111111111111111111111111111
SET optimization_id=11111111111111111111111111111111
SET destination_id=123456789

curl -o update_optimization_destination_RESPONSE.json -g -X PUT -H "Accept: application/json" -H "Content-Type: application/json" -d "@%~dp0update_optimization_destination_data.json" "%url%?api_key=%apikey%&optimization_problem_id=%optimization_id%&route_destination_id=%destination_id%"
exit /b %errorlevel%
