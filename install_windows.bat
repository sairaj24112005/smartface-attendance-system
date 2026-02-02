@echo off
echo ============================================
echo Face Recognition Attendance System
echo Windows Installation Script
echo ============================================
echo.

echo Step 1: Upgrading pip and setuptools...
python -m pip install --upgrade pip setuptools wheel
echo.

echo Step 2: Installing Flask and basic dependencies...
pip install Flask==3.0.0 Werkzeug==3.0.1 Pillow==10.1.0
echo.

echo Step 3: Installing CMake...
pip install cmake
echo.

echo Step 4: Installing dlib (this may take 5-10 minutes)...
echo Please wait...
pip install dlib
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [WARNING] dlib installation failed!
    echo Trying pre-built wheel for Python 3.11...
    pip install https://github.com/z-mahmud22/Dlib_Windows_Python3.x/raw/main/dlib-19.24.1-cp311-cp311-win_amd64.whl
)
echo.

echo Step 5: Installing face_recognition...
pip install face-recognition
echo.

echo Step 6: Installing numpy...
pip install numpy
echo.

echo ============================================
echo Installation Complete!
echo ============================================
echo.
echo Run the application with: python app.py
echo Then open: http://localhost:5000
echo.
pause
