# 🪟 Windows Installation Guide - Face Recognition Attendance System

## ⚠️ Important: Follow Steps in Order!

The face_recognition library requires special setup on Windows. Follow these steps carefully.

---

## 📋 Prerequisites

1. **Python 3.8 - 3.11** (face_recognition has issues with 3.12+)
   - Download from: https://www.python.org/downloads/
   - ✅ During installation, check "Add Python to PATH"

2. **Visual Studio Build Tools** (Required for dlib)
   - Download: https://visualstudio.microsoft.com/visual-cpp-build-tools/
   - Install "Desktop development with C++"
   - Restart your computer after installation

3. **CMake** (Required for dlib)
   - Download: https://cmake.org/download/
   - Or install via pip: `pip install cmake`

---

## 🚀 Step-by-Step Installation

### Step 1: Extract and Navigate
```bash
# Extract the ZIP file
# Open PowerShell or Command Prompt in the extracted folder
cd face-attendance-system
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
```

### Step 3: Activate Virtual Environment
```bash
# PowerShell
venv\Scripts\Activate.ps1

# Command Prompt (cmd)
venv\Scripts\activate.bat
```

### Step 4: Upgrade pip and setuptools
```bash
python -m pip install --upgrade pip setuptools wheel
```

### Step 5: Install Basic Dependencies
```bash
pip install Flask==3.0.0 Werkzeug==3.0.1 Pillow==10.1.0
```

### Step 6: Install CMake
```bash
pip install cmake
```

### Step 7: Install dlib (This takes 5-10 minutes)
```bash
pip install dlib
```

**If dlib installation fails:**

Try the pre-built wheel:
```bash
pip install https://github.com/z-mahmud22/Dlib_Windows_Python3.x/raw/main/dlib-19.24.1-cp311-cp311-win_amd64.whl
```
*(Replace cp311 with your Python version: cp38, cp39, cp310, cp311)*

### Step 8: Install face_recognition
```bash
pip install face-recognition
```

### Step 9: Install numpy (if not already installed)
```bash
pip install numpy
```

### Step 10: Verify Installation
```bash
python verify_installation.py
```

You should see all ✅ checks pass!

---

## 🎯 Run the Application

```bash
python app.py
```

Then open your browser to: **http://localhost:5000**

---

## 🐛 Troubleshooting

### Problem 1: "Cannot import setuptools.build_meta"
**Solution:**
```bash
pip install --upgrade pip setuptools wheel
```

### Problem 2: dlib won't install
**Solution A:** Install Visual Studio Build Tools (see Prerequisites)

**Solution B:** Use pre-built wheel:
```bash
# For Python 3.11
pip install https://github.com/z-mahmud22/Dlib_Windows_Python3.x/raw/main/dlib-19.24.1-cp311-cp311-win_amd64.whl

# For Python 3.10
pip install https://github.com/z-mahmud22/Dlib_Windows_Python3.x/raw/main/dlib-19.24.1-cp310-cp310-win_amd64.whl

# For Python 3.9
pip install https://github.com/z-mahmud22/Dlib_Windows_Python3.x/raw/main/dlib-19.24.1-cp39-cp39-win_amd64.whl
```

### Problem 3: "CMake must be installed"
**Solution:**
```bash
pip install cmake
```
Or download from: https://cmake.org/download/

### Problem 4: numpy build error
**Solution:**
```bash
# Install pre-built numpy wheel
pip install numpy --only-binary :all:
```

### Problem 5: PowerShell script execution error
**Solution:**
```bash
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then activate again
venv\Scripts\Activate.ps1
```

### Problem 6: Python version too new (3.12+)
**Solution:** Uninstall Python 3.12+ and install Python 3.11 or 3.10

---

## ✅ Quick Check Command

Run this to check if everything is installed:
```bash
python -c "import flask; import face_recognition; import numpy; import PIL; print('✅ All dependencies installed!')"
```

---

## 🆘 Still Having Issues?

### Option 1: Use Pre-built Anaconda/Miniconda
1. Install Anaconda: https://www.anaconda.com/download
2. Create environment:
```bash
conda create -n attendance python=3.10
conda activate attendance
conda install -c conda-forge dlib
pip install face-recognition Flask Pillow
```

### Option 2: Use Docker (Advanced)
If you're familiar with Docker, this avoids all Windows installation issues.

### Option 3: Alternative - Use Python 3.10
The most stable version for face_recognition on Windows is Python 3.10.

---

## 📞 Installation Support

If you continue to have issues:
1. Check your Python version: `python --version` (Should be 3.8-3.11)
2. Check if Visual Studio Build Tools are installed
3. Try the Anaconda method (Option 1 above)
4. Consider using a Linux VM or WSL (Windows Subsystem for Linux)

---

## 🎓 Ready to Run!

Once all dependencies are installed successfully, simply run:
```bash
python app.py
```

And visit: **http://localhost:5000**

**Good luck with your project!** 🚀
