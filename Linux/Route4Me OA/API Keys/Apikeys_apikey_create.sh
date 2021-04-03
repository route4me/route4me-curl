#!/bin/bash

# Please, put real value in the parameters api_key

url=https://oa.route4me.com/api/v1/api_keys

xAuthToken=REDACTED_EXPIRED_JWT

# The example refers to the process of creating an API key

curl -o Apikeys_apikey_create_RESPONSE.json -H "Content-Type: application/json" -H "Accept: application/json" -H "x-auth-token: $xAuthToken" -g -k -X POST -d "@Apikeys_apikey_create_data.json" "$url"

echo "Finished..."

sleep 15
