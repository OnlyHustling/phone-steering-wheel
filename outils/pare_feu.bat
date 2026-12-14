@echo off
chcp 65001 >nul
rem Run by 1_INSTALL.bat with administrator rights.
rem Lets the wheel receive the phone, from your local network only.
cd /d "%~dp0.."
netsh advfirewall firewall delete rule name="Phone Steering Wheel" >nul 2>&1
netsh advfirewall firewall add rule name="Phone Steering Wheel" dir=in action=allow protocol=TCP localport=8443,8080 remoteip=localsubnet profile=any >nul
set "PYREEL="
if exist ".venv\python_reel.txt" set /p PYREEL=<".venv\python_reel.txt"
if defined PYREEL netsh advfirewall firewall add rule name="Phone Steering Wheel" dir=in action=allow program="%PYREEL%" remoteip=localsubnet profile=any >nul
exit /b 0
