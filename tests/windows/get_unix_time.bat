@echo off
setlocal
call "%~dp0..\..\Windows\Tracking\get_unix_time.bat" 1970-01-01_00:00:00 result
if not "%result%"=="0" exit /b 1
call "%~dp0..\..\Windows\Tracking\get_unix_time.bat" "1970-01-08 09:08:07" result
if not "%result%"=="637687" exit /b 1
call "%~dp0..\..\Windows\Tracking\get_unix_time.bat" 2000-02-29_12:34:56 result
if not "%result%"=="951827696" exit /b 1
exit /b 0
