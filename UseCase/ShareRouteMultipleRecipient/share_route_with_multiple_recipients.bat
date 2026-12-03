@ECHO OFF
SETLOCAL
:: Share an existing route with each recipient using one request per recipient.

SET URL=https://api.route4me.com/actions/route/share_route.php
SET apikey=11111111111111111111111111111111
SET routeid=8EC394C7D9639F694314D87ADAD1EDC8
SET recipients=recipient1@example.com recipient2@example.com

ECHO ON

FOR %%R IN (%recipients%) DO (
    curl -o "share_route_%%R_RESPONSE.json" -g -X POST -k -F "recipient_email=%%R" "%URL%?api_key=%apikey%&route_id=%routeid%&response_format=json"
)

timeout /t 30
