@ECHO OFF
SETLOCAL

SET "api_key=11111111111111111111111111111111"
IF DEFINED ROUTE4ME_API_KEY SET "api_key=%ROUTE4ME_API_KEY%"
SET "member_id=1"
IF DEFINED ROUTE4ME_MEMBER_ID SET "member_id=%ROUTE4ME_MEMBER_ID%"
SET "route_id=00000000000000000000000000000000"
IF DEFINED ROUTE4ME_ROUTE_ID SET "route_id=%ROUTE4ME_ROUTE_ID%"
SET "course=70"
IF DEFINED ROUTE4ME_COURSE SET "course=%ROUTE4ME_COURSE%"
SET "speed=60"
IF DEFINED ROUTE4ME_SPEED SET "speed=%ROUTE4ME_SPEED%"
SET "lat=55.6884868"
IF DEFINED ROUTE4ME_LAT SET "lat=%ROUTE4ME_LAT%"
SET "lng=12.5366426"
IF DEFINED ROUTE4ME_LNG SET "lng=%ROUTE4ME_LNG%"
SET "device_type=android_phone"
IF DEFINED ROUTE4ME_DEVICE_TYPE SET "device_type=%ROUTE4ME_DEVICE_TYPE%"
SET "device_guid=EXAMPLE_DEVICE"
IF DEFINED ROUTE4ME_DEVICE_GUID SET "device_guid=%ROUTE4ME_DEVICE_GUID%"
SET "device_timestamp=1767225600"
IF DEFINED ROUTE4ME_DEVICE_TIMESTAMP SET "device_timestamp=%ROUTE4ME_DEVICE_TIMESTAMP%"

REM This GET request records a GPS point; configure your own values before running.
curl --get --request GET -o set_gps_position_get_RESPONSE.json "https://api.route4me.com/track/set.php" ^
  --data-urlencode "api_key=%api_key%" ^
  --data-urlencode "format=json" ^
  --data-urlencode "member_id=%member_id%" ^
  --data-urlencode "route_id=%route_id%" ^
  --data-urlencode "course=%course%" ^
  --data-urlencode "speed=%speed%" ^
  --data-urlencode "lat=%lat%" ^
  --data-urlencode "lng=%lng%" ^
  --data-urlencode "device_type=%device_type%" ^
  --data-urlencode "device_guid=%device_guid%" ^
  --data-urlencode "device_timestamp=%device_timestamp%"
