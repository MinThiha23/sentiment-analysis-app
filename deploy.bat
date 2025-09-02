@echo off
echo ========================================
echo   Sentiment Analysis App Deployment
echo ========================================
echo.

echo [1/4] Checking Python installation...
python --version
if %errorlevel% neq 0 (
    echo ERROR: Python not found! Please install Python 3.8+
    pause
    exit /b 1
)

echo.
echo [2/4] Installing required packages...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install packages!
    pause
    exit /b 1
)

echo.
echo [3/4] Testing production server...
echo Starting gunicorn server on port 5000...
echo Press Ctrl+C to stop the server
echo.
python -m gunicorn app:app --bind 0.0.0.0:5000

echo.
echo [4/4] Deployment files ready!
echo.
echo Next steps:
echo 1. Go to https://render.com
echo 2. Sign up and create new Web Service
echo 3. Upload your files or connect GitHub
echo 4. Set build command: pip install -r requirements.txt
echo 5. Set start command: gunicorn app:app
echo 6. Deploy!
echo.
echo Your app will be available at: https://your-app-name.onrender.com
echo.
pause
