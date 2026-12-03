@ECHO OFF
SETLOCAL

SET url=https://wh.route4me.com/modules/api/v5.0/workflows
SET apikey=11111111111111111111111111111111

curl -o create_pod_workflow_RESPONSE.json -X POST -H "Accept: application/json" -H "Content-Type: application/json" --data-binary "@%~dp0create_pod_workflow_data.json" "%url%?api_key=%apikey%"
