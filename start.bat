@echo off
REM ProMedLine Telegram Mini App - Startup Script for Windows

echo.
echo ProMedLine Telegram Mini App - Startup Script
echo.

REM Start Backend
echo Starting Backend (Flask)...
cd backend
pip install -r requirements.txt > nul 2>&1
start cmd /k python app.py
echo Backend started on http://localhost:5000
echo.

REM Wait a bit
timeout /t 2 /nobreak > nul

REM Start Frontend
echo Starting Frontend (Vue)...
cd ../pro-med-line
npm install > nul 2>&1
start cmd /k npm run serve
echo Frontend started on http://localhost:8080
echo.

echo.
echo ========================================
echo Both servers are running!
echo ========================================
echo.
echo Frontend: http://localhost:8080
echo Backend:  http://localhost:5000
echo.
echo Close the command windows to stop the servers.
echo.
pause
