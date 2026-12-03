#!/bin/bash

# Retrieve the activity feed.
# Replace the demo API key and example values with your own.

url=https://api.route4me.com/api.v4/activity_feed.php
apikey=11111111111111111111111111111111
offset=0
limit=20

curl -o get_activity_feed_RESPONSE.json --get --data-urlencode "api_key=$apikey" --data-urlencode "offset=$offset" --data-urlencode "limit=$limit" "$url"
