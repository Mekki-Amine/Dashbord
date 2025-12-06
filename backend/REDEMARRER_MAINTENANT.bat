@echo off
echo ========================================
echo   REDEMARRAGE FORCE DU SERVEUR
echo ========================================
echo.
echo Ce script va:
echo   1. Arreter tous les processus Python
echo   2. Supprimer le cache
echo   3. Redemarrer le serveur
echo.
pause

echo.
echo Etape 1: Arret des processus Python...
taskkill /F /IM python.exe 2>nul
timeout /t 2 /nobreak >nul

echo.
echo Etape 2: Suppression du cache...
cd /d %~dp0
rmdir /s /q __pycache__ 2>nul
del /s /q *.pyc 2>nul
echo Cache supprime!

echo.
echo Etape 3: Demarrage du serveur...
echo.
python app.py

pause

