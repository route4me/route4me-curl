@echo off
setlocal

SET url=https://api.route4me.com/api.v4/predict-optimization-time.php
SET apikey=11111111111111111111111111111111

curl -o predict_optimization_time_RESPONSE.json -g -X POST -H "Accept: application/json" -H "Content-Type: application/json" -d "@%~dp0predict_optimization_time_data.json" "%url%?api_key=%apikey%"
exit /b %errorlevel%
