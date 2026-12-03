@ECHO OFF

:: Replace the demo API key and sample IDs, filters or timestamps before use.
SET url=https://wh.route4me.com/modules/api/v5.0/orders/archive
SET apikey=11111111111111111111111111111111

curl -o get_archived_orders_RESPONSE.json -H "Accept: application/json" -X POST -H "Content-Type: application/json" --data-binary "@%~dp0get_archived_orders_data.json" "%url%?api_key=%apikey%"
