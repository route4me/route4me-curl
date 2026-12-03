@ECHO OFF

:: Replace the demo API key and sample IDs, filters or timestamps before use.
SET url=https://wh.route4me.com/modules/api/v5.0/orders-platform/order-custom-user-fields
SET apikey=11111111111111111111111111111111
SET custom_field_uuid=00000000-0000-0000-0000-000000000000

curl -o update_order_custom_field_RESPONSE.json -H "Accept: application/json" -X PUT -H "Content-Type: application/json" --data-binary "@%~dp0update_order_custom_field_data.json" "%url%/%custom_field_uuid%?api_key=%apikey%"
