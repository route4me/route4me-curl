@echo off
setlocal enableextensions
set "stamp=%~1"

rem Prefix zero-padded fields with 1 so SET /A reads 08 and 09 as decimal.
set /a "year=1%stamp:~0,4%-10000, month=1%stamp:~5,2%-100, day=1%stamp:~8,2%-100"
set /a "hour=1%stamp:~11,2%-100, minute=1%stamp:~14,2%-100, second=1%stamp:~17,2%-100"

set /a "z=(14-month)/12, y=year-z"
set /a "days=y*365+y/4-y/100+y/400+(153*(month+12*z-3)+2)/5+day-719469"
set /a "ut=days*86400+hour*3600+minute*60+second"
echo ut=%ut%
endlocal & set "%~2=%ut%" & exit /b 0
