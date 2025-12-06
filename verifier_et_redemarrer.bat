@echo off
echo ========================================
echo VERIFICATION ET REDEMARRAGE DU SERVEUR
echo ========================================
echo.

echo Etape 1: Arret des processus Python...
taskkill /F /IM python.exe 2>nul
if %errorlevel% == 0 (
    echo Processus Python arretes.
) else (
    echo Aucun processus Python trouve.
)
echo.

echo Etape 2: Attente de 2 secondes...
timeout /t 2 /nobreak >nul
echo.

echo Etape 3: Demarrage du serveur Flask...
cd backend
python app.py
pause

