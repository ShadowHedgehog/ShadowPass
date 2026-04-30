@echo off
title ShadowPass Project Setup

:menu
cls
echo ShadowPass Project Setup
echo Press the approprite key to start an action
echo 1) Install required Python packages
echo 2) Uninstall Python packages
echo 3) List installed Python packages
echo 4) Github page
set /p menu=
if %menu%==1 goto install
if %menu%==2 goto uninstall
if %menu%==3 goto checkpy
if %menu%==4 start https://github.com/ShadowHedgehog/ShadowPass
goto menu

:install
cls
echo The setup is now installing the required python packages needed to use this source code
echo Packages: colorama, pyperclip
echo.
py -m pip install colorama
py -m pip install pyperclip
pause
goto exit

:uninstall
cls
echo The setup is now uninstalling the python packages that was used for this source code
echo Packages: colorama, pyperclip
echo.
py -m pip uninstall colorama
py -m pip uninstall pyperclip
pause
goto exit

:checkpy
cls
py -m pip list
pause
goto menu