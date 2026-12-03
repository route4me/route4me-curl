@ECHO OFF

:: Replace the demo API key and sample IDs, filters or timestamps before use.
SET url=https://wh.route4me.com/modules/api/v5.0/orders-platform/order-custom-user-fields
SET apikey=11111111111111111111111111111111

curl -o get_order_custom_fields_RESPONSE.json -H "Accept: application/json" --get --data-urlencode "api_key=%apikey%" "%url%"
