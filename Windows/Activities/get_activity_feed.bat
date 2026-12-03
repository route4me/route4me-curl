@ECHO OFF

:: Retrieve the activity feed.
:: Replace the demo API key and example values with your own.

SET url=https://api.route4me.com/api.v4/activity_feed.php
SET "apikey=11111111111111111111111111111111"
SET "offset=0"
SET "limit=20"

curl -o get_activity_feed_RESPONSE.json --get --data-urlencode "api_key=%apikey%" --data-urlencode "offset=%offset%" --data-urlencode "limit=%limit%" "%url%"
