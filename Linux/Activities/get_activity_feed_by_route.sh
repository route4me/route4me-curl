#!/bin/bash

# Retrieve activity feed entries for one route and activity type.
# Replace the demo API key and example values with your own.

url=https://api.route4me.com/api.v4/activity_feed.php
apikey=11111111111111111111111111111111
route_id=5C15E83A4BE005BCD1537955D28D51D7
activity_type=insert-destination

curl -o get_activity_feed_by_route_RESPONSE.json --get --data-urlencode "api_key=$apikey" --data-urlencode "route_id=$route_id" --data-urlencode "activity_type=$activity_type" "$url"
