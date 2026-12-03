#!/bin/bash

url=https://wh.route4me.com/modules/api/v5.0/workflows
apikey=11111111111111111111111111111111
workflow_guid=00000000-0000-0000-0000-000000000000

script_path=${BASH_SOURCE[0]}
case "$script_path" in */*) script_dir=${script_path%/*} ;; *) script_dir=. ;; esac
curl -o update_pod_workflow_RESPONSE.json -X PUT -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@$script_dir/update_pod_workflow_data.json" "$url/$workflow_guid?api_key=$apikey"
