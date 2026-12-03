@ECHO OFF
SETLOCAL

SET url=https://wh.route4me.com/modules/api/v5.0/workflows
SET apikey=11111111111111111111111111111111

curl -o list_pod_workflows_RESPONSE.json -X GET -H "Accept: application/json" --get --data-urlencode "api_key=%apikey%" --data-urlencode "per_page=10" --data-urlencode "search_query=Example delivery" "%url%"
