@ECHO OFF
SETLOCAL

SET "url=https://api.route4me.com/api.v4/telematics/register.php"
SET "apikey=11111111111111111111111111111111"
SET "member_id=1"

REM Replace the sample values before running; see README.md in this directory.
curl -X GET "%url%?api_key=%apikey%&member_id=%member_id%"
