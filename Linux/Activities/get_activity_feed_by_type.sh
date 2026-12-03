#!/bin/bash

# Retrieve activity feed entries of one type.
# Replace the demo API key and example values with your own.

url=https://api.route4me.com/api.v4/activity_feed.php
apikey=11111111111111111111111111111111
activity_type=insert-destination

curl -o get_activity_feed_by_type_RESPONSE.json --get --data-urlencode "api_key=$apikey" --data-urlencode "activity_type=$activity_type" "$url"
