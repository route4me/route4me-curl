#!/bin/bash

url=https://api.route4me.com/api.v4/address_book.php
apikey=11111111111111111111111111111111
search_text="Main Street"
fields=first_name,address_email
offset=0
limit=20
display=routed

# Search selected fields and restrict results to routed contacts.
# display can be all, routed, or unrouted; cURL encodes each query value.
curl -o Addressbook_search_with_display_RESPONSE.json --get \
  --data-urlencode "api_key=$apikey" --data-urlencode "query=$search_text" \
  --data-urlencode "fields=$fields" --data-urlencode "offset=$offset" \
  --data-urlencode "limit=$limit" --data-urlencode "display=$display" "$url"
