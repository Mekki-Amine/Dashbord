@echo off
echo ========================================
echo   REDEMARRAGE DU SERVEUR BACKEND
echo ========================================
echo.
echo Appuyez sur Ctrl+C pour arreter le serveur actuel si il tourne
echo.
pause
echo.
echo Demarrage du serveur...
echo.
cd /d %~dp0
python app.py
pause

