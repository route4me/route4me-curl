@ECHO OFF
SETLOCAL

SET "url=https://wh.route4me.com/modules/api/v5.0/vehicles/sync/pending"
SET "apikey=11111111111111111111111111111111"

REM Replace the gateway IDs and vehicle fields in the adjacent JSON file.
curl -X POST "%url%?api_key=%apikey%" -H "Content-Type: application/json" --data-binary "@%~dp0sync_pending_telematics_data.json"
