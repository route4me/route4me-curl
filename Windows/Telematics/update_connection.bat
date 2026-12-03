@ECHO OFF
SETLOCAL

SET "url=https://api.route4me.com/api.v4/telematics/connections.php"
SET "api_token=REPLACE_WITH_TELEMATICS_API_TOKEN"
SET "connection_token=REPLACE_WITH_CONNECTION_TOKEN"

REM Replace the sample values before running; see README.md in this directory.
curl -X PUT "%url%?api_token=%api_token%&connection_token=%connection_token%" -H "Content-Type: application/json" --data-binary "@%~dp0update_connection_data.json"
