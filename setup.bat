@echo off
echo ============================================================
echo   J.A.R.V.I.S - Setup Script
echo ============================================================
echo.

:: Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH.
    pause
    exit /b 1
)

echo [1/4] Installing Python dependencies...
py -3.10 -m pip install -r requirements.txt

echo.
echo [2/4] Installing PyAudio (required for microphone input)...
pip install pyaudio

echo.
echo [3/4] Installing OpenCV with face recognition support...
pip install opencv-python opencv-contrib-python

echo.
echo [4/4] Setup complete!
echo.
echo ============================================================
echo   NEXT STEPS:
echo   1. Run: python "Face recognition\sample_generator.py"
echo      (captures your face for authentication)
echo   2. Run: python "Face recognition\model_trainer.py"
echo      (trains the face recognition model)
echo   3. Run: python jarvis.py
echo      (starts JARVIS!)
echo.
echo   NOTE: You can skip steps 1 and 2 - JARVIS will still
echo   work without face authentication.
echo ============================================================
pause
