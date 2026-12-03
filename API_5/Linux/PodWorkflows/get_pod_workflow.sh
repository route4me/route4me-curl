#!/bin/bash

url=https://wh.route4me.com/modules/api/v5.0/workflows
apikey=11111111111111111111111111111111
workflow_guid=00000000-0000-0000-0000-000000000000

curl -o get_pod_workflow_RESPONSE.json -X GET -H "Accept: application/json" "$url/$workflow_guid?api_key=$apikey"
