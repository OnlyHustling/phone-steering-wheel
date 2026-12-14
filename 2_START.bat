@echo off
chcp 65001 >nul
cd /d "%~dp0"

rem ---- Language: English by default, French if Windows is in French ----
set "LANGUE=en"
set "LOC=en"
for /f "tokens=3" %%a in ('reg query "HKCU\Control Panel\International" /v LocaleName 2^>nul') do set "LOC=%%a"
if /i "%LOC:~0,2%"=="fr" set "LANGUE=fr"
if "%LANGUE%"=="fr" goto msg_fr
:msg_en
set "M_TITLE=Phone Steering Wheel (keep this window open while you play)"
set "M_NOTINST= The wheel is not installed yet."
set "M_FIRST= First, double-click 1_INSTALL.bat."
set "M_STOP1= The wheel has stopped. If an error message is written above,"
set "M_STOP2= look at the part "If it does not work" in the user guide."
goto msg_fin
:msg_fr
set "M_TITLE=Volant téléphone (laisse cette fenêtre ouverte pendant que tu joues)"
set "M_NOTINST= Le volant n'est pas encore installé."
set "M_FIRST= Double-clique d'abord sur 1_INSTALL.bat."
set "M_STOP1= Le volant s'est arrêté. Si un message d'erreur est écrit au-dessus,"
set "M_STOP2= regarde la partie "Si ça ne marche pas" du mode d'emploi."
:msg_fin

title %M_TITLE%
if exist ".venv\Scripts\python.exe" goto lancer
echo.
echo %M_NOTINST%
echo %M_FIRST%
echo.
pause
exit /b 1
:lancer
set VGAMEPAD_SKIP_VIGEMBUS_INSTALL=true
".venv\Scripts\python.exe" -I -X utf8 -u serveur\volant.py
echo.
echo %M_STOP1%
echo %M_STOP2%
pause
