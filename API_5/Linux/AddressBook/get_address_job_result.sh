#!/bin/bash

base_url=https://wh.route4me.com/modules/api/v5.0/address-book/addresses
apikey=11111111111111111111111111111111
job_id=00000000-0000-0000-0000-000000000000

curl -o get_address_job_result_RESPONSE.json -X GET -H "Accept: application/json" --get --data-urlencode "api_key=$apikey" "$base_url/job-tracker/result/$job_id"
