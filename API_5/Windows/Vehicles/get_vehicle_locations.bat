@echo off
setlocal

SET url=https://wh.route4me.com/modules/api/v5.0/vehicles/location
SET apikey=11111111111111111111111111111111
SET vehicle_id_one=11111111111111111111111111111111
SET vehicle_id_two=22222222222222222222222222222222

rem Replace both IDs with the vehicles whose latest locations you want to retrieve.
curl -o get_vehicle_locations_RESPONSE.json -g --get -H "Accept: application/json" --data-urlencode "ids[]=%vehicle_id_one%" --data-urlencode "ids[]=%vehicle_id_two%" "%url%?api_key=%apikey%"
exit /b %errorlevel%
