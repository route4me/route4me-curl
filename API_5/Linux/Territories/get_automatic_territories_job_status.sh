#!/bin/bash
set -eu
: "${ROUTE4ME_API_KEY:?Set ROUTE4ME_API_KEY}"
: "${ROUTE4ME_TERRITORY_JOB_ID:?Set ROUTE4ME_TERRITORY_JOB_ID}"

curl --fail --silent --show-error --request GET --header "Accept: application/json" \
  "https://wh.route4me.com/modules/api/v5.0/automatic-territories/job-tracker/status/$ROUTE4ME_TERRITORY_JOB_ID?api_key=$ROUTE4ME_API_KEY"
