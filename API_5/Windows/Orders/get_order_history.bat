@ECHO OFF

:: Replace the demo API key and sample IDs, filters or timestamps before use.
SET url=https://wh.route4me.com/modules/api/v5.0/orders/history
SET apikey=11111111111111111111111111111111
SET order_id=1

curl -o get_order_history_RESPONSE.json -H "Accept: application/json" --get --data-urlencode "api_key=%apikey%" --data-urlencode "order_id=%order_id%" "%url%"
