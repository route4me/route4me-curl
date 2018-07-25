ECHO OFF

:: Please, put real values n the parameters originApiKey and authToken
SET url=https://oa.route4me.com/api/v1/statistics/telematic-connection/created/count-grouped
SET authToken=REDACTED_EXPIRED_JWT
SET from_ts=1526649668
SET trim_ts=1529328068

:: The example refers to the process of getting the statistics of the created telemtatics connections

ECHO ON

curl -o Statistics_telematics_connections_created_RESPONSE.json -H "Accept: application/json" -g -k -X GET  "%url%?auth_token=%authToken%&from_ts=%from_ts%&trim_ts=%trim_ts%"

timeout /t 30