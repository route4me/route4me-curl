@ECHO OFF
SETLOCAL

SET url=https://api.route4me.com/api.v4/address_book.php
SET apikey=11111111111111111111111111111111
SET address_id=4623361
SET offset=0
SET limit=10

:: Retrieve a specified address-book contact with explicit pagination.
curl -o Addressbook_get_contact_with_pagination_RESPONSE.json -X GET "%url%?api_key=%apikey%&address_id=%address_id%&offset=%offset%&limit=%limit%"
