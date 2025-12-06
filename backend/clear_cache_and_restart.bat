@echo off
echo ========================================
echo   SUPPRESSION DU CACHE ET REDEMARRAGE
echo ========================================
echo.

echo Suppression du cache Python...
cd /d %~dp0
rmdir /s /q __pycache__ 2>nul
if %errorlevel% == 0 (
    echo Cache supprime avec succes!
) else (
    echo Pas de cache a supprimer.
)
echo.

echo Suppression des fichiers .pyc...
del /s /q *.pyc 2>nul
echo.

echo ========================================
echo   DEMARRAGE DU SERVEUR
echo ========================================
echo.
python app.py
pause

