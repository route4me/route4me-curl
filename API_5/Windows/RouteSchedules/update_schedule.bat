@ECHO OFF
SETLOCAL

SET url=https://wh.route4me.com/modules/api/v5.0/recurring-routes/schedules
SET apikey=11111111111111111111111111111111
SET schedule_uid=00000000000000000000000000000000

curl -o update_schedule_RESPONSE.json -X PUT -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@%~dp0update_schedule_data.json" "%url%/%schedule_uid%?api_key=%apikey%"
