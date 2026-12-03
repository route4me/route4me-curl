@ECHO OFF

:: Replace the demo API key and sample IDs, filters or timestamps before use.
SET url=https://api.route4me.com/api.v4/orders/changes.php
SET apikey=11111111111111111111111111111111
SET last_known_ts=1767225600

curl -o get_orders_updates_RESPONSE.json -H "Accept: application/json" --get --data-urlencode "api_key=%apikey%" --data-urlencode "last_known_ts=%last_known_ts%" "%url%"
