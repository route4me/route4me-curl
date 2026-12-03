@ECHO OFF
SETLOCAL

SET url=https://api.route4me.com/actions/route/delete_route_destination.php
SET apikey=11111111111111111111111111111111
SET route_destination_ids=123456789,234567890

curl -o delete_route_destinations_action_RESPONSE.json -X POST -H "Accept: application/json" -F "route_destination_ids=%route_destination_ids%" "%url%?api_key=%apikey%&format=json"
