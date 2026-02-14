@echo off
echo ===================================================
echo   Starting Personal Career Navigator Servers...
echo ===================================================

echo Starting Recommendation Engine (Port 5000)...
start "Recommendation Engine" python recommendation/app.py

echo Starting Auth Server (Port 5001)...
start "Auth Server" python auth/auth_server.py

echo.
echo ===================================================
echo   Servers running!
echo   Front-end: Use VS Code Live Server (Port 5500)
echo ===================================================
echo.
pause
