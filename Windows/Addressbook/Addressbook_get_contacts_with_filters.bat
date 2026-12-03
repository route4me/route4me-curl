@ECHO OFF
SETLOCAL

SET apikey=11111111111111111111111111111111
SET url=https://api.route4me.com/api.v4/address_book.php

curl -o Addressbook_get_contacts_with_filters_RESPONSE.json -X GET --get --data-urlencode "api_key=%apikey%" --data-urlencode "address_id=4623361,6281217" --data-urlencode "query=Main Street" --data-urlencode "fields=address_id,address_1,first_name" --data-urlencode "offset=0" --data-urlencode "limit=10" --data-urlencode "start=1609459200" --data-urlencode "end=1640995200" --data-urlencode "display=all" "%url%"
