#!/bin/bash

url=https://api.route4me.com/api.v4/telematics/connections.php
api_token=REPLACE_WITH_TELEMATICS_API_TOKEN
connection_token=REPLACE_WITH_CONNECTION_TOKEN

# Replace the sample values before running; see README.md in this directory.
curl -X DELETE "$url?api_token=$api_token&connection_token=$connection_token"
