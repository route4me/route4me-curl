@ECHO OFF
SETLOCAL

SET url=https://api.route4me.com/api.v4/address_book.php
SET apikey=11111111111111111111111111111111

:: Retrieve contacts without optional filters or pagination parameters.
curl -o Addressbook_get_contacts_without_filters_RESPONSE.json -X GET "%url%?api_key=%apikey%"
