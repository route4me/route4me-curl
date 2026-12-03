@ECHO OFF

:: Replace the demo API key and example location type ID before use.
SET url=https://wh.route4me.com/modules/api/v5.0/address-book/locations/types
SET apikey=11111111111111111111111111111111
SET location_type_id=example-location-type-id

curl -o update_location_type_RESPONSE.json -X PUT -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@%~dp0update_location_type_data.json" "%url%/%location_type_id%?api_key=%apikey%"
