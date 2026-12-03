#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"
: "${ROUTE4ME_NOTE_ID:?Set ROUTE4ME_NOTE_ID}"
payload=${1:?Usage: bash update_note.sh PAYLOAD_JSON}

curl --fail --silent --show-error --request POST --header "Accept: application/json" \
  --header "Content-Type: application/json" --data-binary "@$payload" \
  "https://wh.route4me.com/modules/api/v5.0/notes/$ROUTE4ME_NOTE_ID?api_key=$ROUTE4ME_API_KEY"
