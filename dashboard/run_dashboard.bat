@echo off
cd /d "%~dp0.."
echo ============================================
echo  Predictive Maintenance Dashboard
echo ============================================
echo Clearing Python cache...
if exist "dashboard\__pycache__" rmdir /s /q "dashboard\__pycache__"
for /d %%i in (dashboard\__pycache__*) do rmdir /s /q "%%i" 2>nul
echo Stopping old Streamlit on port 8501...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8501 ^| findstr LISTENING') do taskkill /F /PID %%a >nul 2>&1
echo.
echo Starting dashboard...
echo Open: http://localhost:8501
echo.
"%~dp0..\venv\Scripts\streamlit.exe" run dashboard\app.py --server.port 8501
pause
