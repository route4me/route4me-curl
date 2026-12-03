@ECHO OFF

:: Replace the demo API key and the sample values in the accompanying JSON file.
SET url=https://wh.route4me.com/modules/api/v5.0/address-barcodes
SET apikey=11111111111111111111111111111111

curl -o save_address_barcodes_RESPONSE.json -X POST -H "Content-Type: application/json" --data-binary "@%~dp0save_address_barcodes_data.json" "%url%?api_key=%apikey%"
