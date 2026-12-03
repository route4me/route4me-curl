@ECHO OFF
SETLOCAL

SET url=https://wh.route4me.com/modules/api/v5.0/workflows
SET apikey=11111111111111111111111111111111
SET workflow_guid=00000000-0000-0000-0000-000000000000

curl -o update_pod_workflow_RESPONSE.json -X PUT -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@%~dp0update_pod_workflow_data.json" "%url%/%workflow_guid%?api_key=%apikey%"
