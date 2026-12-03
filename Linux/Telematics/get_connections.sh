#!/bin/bash

url=https://api.route4me.com/api.v4/telematics/connections.php
api_token=REPLACE_WITH_TELEMATICS_API_TOKEN

# Replace the sample values before running; see README.md in this directory.
curl -X GET "$url?api_token=$api_token"
