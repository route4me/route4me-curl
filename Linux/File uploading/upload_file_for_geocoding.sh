#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"
: "${ROUTE4ME_UPLOAD_ID:?Set ROUTE4ME_UPLOAD_ID}"
: "${ROUTE4ME_UPLOAD_FILE:?Set ROUTE4ME_UPLOAD_FILE}"

curl --fail --silent --show-error --request POST --header "Accept: application/json" \
  --form "strFilename=@$ROUTE4ME_UPLOAD_FILE" \
  "https://api.route4me.com/actions/upload/csv-xls-geocode.php?api_key=$ROUTE4ME_API_KEY&strUploadID=$ROUTE4ME_UPLOAD_ID"
