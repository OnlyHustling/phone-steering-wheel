@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PYTHONUTF8=1
set "VERIF=import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)"
set "PYLOCAL=%LOCALAPPDATA%\Programs\Python\Python312\python.exe"

rem ---- Language: English by default, French if Windows is in French ----
set "LANGUE=en"
set "LOC=en"
for /f "tokens=3" %%a in ('reg query "HKCU\Control Panel\International" /v LocaleName 2^>nul') do set "LOC=%%a"
if /i "%LOC:~0,2%"=="fr" set "LANGUE=fr"
if "%LANGUE%"=="fr" goto msg_fr
:msg_en
set "M_TITLE=Phone Steering Wheel - install"
set "M_BANNER=   PHONE STEERING WHEEL: install (only once)"
set "M_S1= [1/5] Looking for Python on your PC..."
set "M_NOPY=       Python is not here. I will install it (free, about 2 minutes)..."
set "M_MANUAL= I cannot install Python by myself. Please do it by hand:"
set "M_MAN1=   1. The Python page will open. Click the yellow "Download Python" button."
set "M_MAN2=   2. Open the file you downloaded."
set "M_MAN3=   3. VERY IMPORTANT: tick the box "Add python.exe to PATH" at the bottom."
set "M_MAN4=   4. Click "Install Now" and wait until it ends."
set "M_MAN5=   5. Double-click 1_INSTALL.bat again."
set "M_VENVERR= Error: I could not set up Python. Restart the PC, then run 1_INSTALL.bat again."
set "M_S2= [2/5] Downloading the parts of the wheel (1 to 2 minutes)..."
set "M_S3= [3/5] The virtual controller (ViGEmBus driver)..."
set "M_VIG1=       A window called "ViGEmBus Setup" will open."
set "M_VIG2=       Click Next, tick "I accept", then click Install. If Windows asks, answer Yes."
set "M_VIG3=       At the end, click Finish."
set "M_VIGFAIL=       The driver is not installed. Run 1_INSTALL.bat again and be sure to click Install."
set "M_VIGOK=       Virtual controller: OK"
set "M_S4A= [4/5] Opening the Windows firewall for the wheel (your Wi-Fi only)."
set "M_S4B=       Windows will ask "Do you want to allow...": answer Yes."
set "M_FWSKIP=       (No problem if you said No: Windows will ask you again at the first start.)"
set "M_S5= [5/5] Putting a shortcut "Phone Steering Wheel" on the desktop..."
set "M_DONE1=   IT IS INSTALLED!"
set "M_DONE2=   To play: double-click "Phone Steering Wheel""
set "M_DONE3=   on the desktop (or on 2_START.bat)."
set "M_CHOICE=YN"
set "M_ASK=  Start the wheel now? Type Y for yes, N for no: "
set "M_NETERR= The download failed. Check that the Internet works, then run 1_INSTALL.bat again."
goto msg_fin
:msg_fr
set "M_TITLE=Volant téléphone - installation"
set "M_BANNER=   VOLANT TÉLÉPHONE : installation (une seule fois)"
set "M_S1= [1/5] Je cherche Python sur ton PC..."
set "M_NOPY=       Python n'est pas là. Je l'installe (gratuit, environ 2 minutes)..."
set "M_MANUAL= Je n'arrive pas à installer Python tout seul. Fais-le à la main :"
set "M_MAN1=   1. La page de Python va s'ouvrir. Clique sur le bouton jaune "Download Python"."
set "M_MAN2=   2. Ouvre le fichier téléchargé."
set "M_MAN3=   3. TRÈS IMPORTANT : coche la case "Add python.exe to PATH" en bas."
set "M_MAN4=   4. Clique sur "Install Now" et attends la fin."
set "M_MAN5=   5. Double-clique de nouveau sur 1_INSTALL.bat."
set "M_VENVERR= Erreur : je n'ai pas pu préparer Python. Redémarre le PC puis relance 1_INSTALL.bat."
set "M_S2= [2/5] Je télécharge les morceaux du volant (1 à 2 minutes)..."
set "M_S3= [3/5] La manette virtuelle (pilote ViGEmBus)..."
set "M_VIG1=       Une fenêtre "ViGEmBus Setup" va s'ouvrir."
set "M_VIG2=       Clique sur Next, coche "I accept", puis Install. Si Windows demande, réponds Oui."
set "M_VIG3=       À la fin, clique sur Finish."
set "M_VIGFAIL=       Le pilote n'est pas installé. Relance 1_INSTALL.bat et clique bien sur Install."
set "M_VIGOK=       Manette virtuelle : OK"
set "M_S4A= [4/5] J'ouvre le pare-feu de Windows pour le volant (ton Wi-Fi seulement)."
set "M_S4B=       Windows va demander "Voulez-vous autoriser..." : réponds Oui."
set "M_FWSKIP=       (Pas grave si tu as dit Non : Windows te le redemandera au premier lancement.)"
set "M_S5= [5/5] Je mets un raccourci "Phone Steering Wheel" sur le bureau..."
set "M_DONE1=   C'EST INSTALLÉ !"
set "M_DONE2=   Pour jouer : double-clique sur "Phone Steering Wheel""
set "M_DONE3=   sur le bureau (ou sur 2_START.bat)."
set "M_CHOICE=ON"
set "M_ASK=  Lancer le volant maintenant ? Tape O pour oui, N pour non : "
set "M_NETERR= Le téléchargement a raté. Vérifie qu'Internet marche, puis relance 1_INSTALL.bat."
:msg_fin

title %M_TITLE%
echo.
echo  ==================================================
echo %M_BANNER%
echo  ==================================================
echo.

if exist ".venv\Scripts\python.exe" goto paquets

echo %M_S1%
py -3 -c "%VERIF%" >nul 2>&1 && goto avec_py
python -c "%VERIF%" >nul 2>&1 && goto avec_python
if exist "%PYLOCAL%" goto avec_local

echo %M_NOPY%
where winget >nul 2>&1 || goto sans_winget
winget install -e --id Python.Python.3.12 --scope user --accept-package-agreements --accept-source-agreements
if exist "%PYLOCAL%" goto avec_local

:sans_winget
echo.
echo %M_MANUAL%
echo %M_MAN1%
echo %M_MAN2%
echo %M_MAN3%
echo %M_MAN4%
echo %M_MAN5%
start "" "https://www.python.org/downloads/windows/"
echo.
pause
exit /b 1

:avec_py
py -3 -m venv .venv
goto venv_fait
:avec_python
python -m venv .venv
goto venv_fait
:avec_local
"%PYLOCAL%" -m venv .venv
goto venv_fait

:venv_fait
if exist ".venv\Scripts\python.exe" goto paquets
echo %M_VENVERR%
pause
exit /b 1

:paquets
echo %M_S2%
set VGAMEPAD_SKIP_VIGEMBUS_INSTALL=true
".venv\Scripts\python.exe" -m pip install --disable-pip-version-check -q -r requirements.txt
if errorlevel 1 goto erreur_internet

echo %M_S3%
sc query ViGEmBus >nul 2>&1 && goto pilote_ok
set "ARCH=x64"
if /i "%PROCESSOR_ARCHITECTURE%"=="x86" if not defined PROCESSOR_ARCHITEW6432 set "ARCH=x86"
echo %M_VIG1%
echo %M_VIG2%
echo %M_VIG3%
msiexec /i ".venv\Lib\site-packages\vgamepad\win\vigem\install\%ARCH%\ViGEmBusSetup_%ARCH%.msi"
sc query ViGEmBus >nul 2>&1 && goto pilote_ok
echo %M_VIGFAIL%
pause
exit /b 1
:pilote_ok
echo %M_VIGOK%

echo %M_S4A%
echo %M_S4B%
".venv\Scripts\python.exe" -c "import sys, pathlib; pathlib.Path('.venv/python_reel.txt').write_text(sys._base_executable, encoding='utf-8')"
powershell -NoProfile -Command "Start-Process -FilePath '%~dp0outils\pare_feu.bat' -Verb RunAs -Wait" >nul 2>&1
if errorlevel 1 echo %M_FWSKIP%

echo %M_S5%
powershell -NoProfile -Command "$s=(New-Object -ComObject WScript.Shell).CreateShortcut([Environment]::GetFolderPath('Desktop')+'\Phone Steering Wheel.lnk'); $s.TargetPath='%~dp02_START.bat'; $s.WorkingDirectory='%~dp0'; $s.IconLocation='%SystemRoot%\System32\joy.cpl,0'; $s.Save()" >nul 2>&1

echo.
echo  ==================================================
echo %M_DONE1%
echo %M_DONE2%
echo %M_DONE3%
echo  ==================================================
echo.
choice /c %M_CHOICE% /n /m "%M_ASK%"
if errorlevel 2 exit /b 0
start "" "%~dp02_START.bat"
exit /b 0

:erreur_internet
echo.
echo %M_NETERR%
pause
exit /b 1
