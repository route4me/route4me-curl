#!/bin/bash

url=https://api.route4me.com/api.v4/telematics/connections.php
api_token=REPLACE_WITH_TELEMATICS_API_TOKEN
connection_token=REPLACE_WITH_CONNECTION_TOKEN
script_dir=${BASH_SOURCE[0]%/*}
if [[ "$script_dir" == "${BASH_SOURCE[0]}" ]]; then script_dir=.; fi
script_dir=$(cd -- "$script_dir" && pwd)

# Replace the sample values before running; see README.md in this directory.
curl -X PUT "$url?api_token=$api_token&connection_token=$connection_token" -H "Content-Type: application/json" --data-binary "@$script_dir/update_connection_data.json"
