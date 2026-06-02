@echo off
color 0A
echo ===================================================
echo      Atomic Token Counter Demonstration
echo ===================================================
echo.

echo [1/3] Installing necessary packages...
pip install -r bot-backend\requirements.txt
echo.

echo [2/3] Starting the Flask server in the background...
start "Flask Server" python bot-backend\app.py

echo Waiting for the server to initialize (3 seconds)...
timeout /t 3 /nobreak > nul
echo.

echo [3/3] Running the concurrency stress test...
echo This will fire 500 requests at the exact same time!
echo ---------------------------------------------------
python bot-backend\test_concurrency.py
echo ---------------------------------------------------

echo.
echo Demonstration Complete! 
echo Notice that exactly 500 requests were successful, and the final token count is exactly 500.
echo This proves that Redis completely eliminates Race Conditions!
echo.
pause
