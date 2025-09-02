@echo off
echo Starting Sentiment Analysis App...
echo.
echo Installing required packages...
pip install -r requirements.txt
echo.
echo Starting the web application...
echo.
echo The app will open in your browser at: http://localhost:5000
echo.
echo Press Ctrl+C to stop the application
echo.
python app.py
pause
