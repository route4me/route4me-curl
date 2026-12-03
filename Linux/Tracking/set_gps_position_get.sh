#!/bin/bash

api_key=${ROUTE4ME_API_KEY:-"11111111111111111111111111111111"}
member_id=${ROUTE4ME_MEMBER_ID:-"1"}
route_id=${ROUTE4ME_ROUTE_ID:-"00000000000000000000000000000000"}
course=${ROUTE4ME_COURSE:-"70"}
speed=${ROUTE4ME_SPEED:-"60"}
lat=${ROUTE4ME_LAT:-"55.6884868"}
lng=${ROUTE4ME_LNG:-"12.5366426"}
device_type=${ROUTE4ME_DEVICE_TYPE:-"android_phone"}
device_guid=${ROUTE4ME_DEVICE_GUID:-"EXAMPLE_DEVICE"}
device_timestamp=${ROUTE4ME_DEVICE_TIMESTAMP:-"1767225600"}

# This GET request records a GPS point; configure your own values before running.
curl --get --request GET -o set_gps_position_get_RESPONSE.json "https://api.route4me.com/track/set.php" \
  --data-urlencode "api_key=$api_key" \
  --data-urlencode "format=json" \
  --data-urlencode "member_id=$member_id" \
  --data-urlencode "route_id=$route_id" \
  --data-urlencode "course=$course" \
  --data-urlencode "speed=$speed" \
  --data-urlencode "lat=$lat" \
  --data-urlencode "lng=$lng" \
  --data-urlencode "device_type=$device_type" \
  --data-urlencode "device_guid=$device_guid" \
  --data-urlencode "device_timestamp=$device_timestamp"
