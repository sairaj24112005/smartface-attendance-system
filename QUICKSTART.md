# 🚀 Quick Start Guide

## Installation & Setup (5 Minutes)

### Step 1: Install Python
Make sure you have Python 3.8 or higher installed.
```bash
python --version
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

**⏳ Note**: This may take 5-10 minutes. The face_recognition library requires several components.

### Step 4: Run the Application
```bash
python app.py
```

### Step 5: Open Browser
Visit: `http://localhost:5000`

---

## First-Time Usage Flow

### 1️⃣ Register a User
1. Click **Register** in navigation
2. Fill in your details
3. Click "Start Camera"
4. Capture your face
5. Submit the form

### 2️⃣ Mark Attendance
1. Go to **Attendance** page
2. Select Entry or Exit
3. Capture your face
4. Submit

### 3️⃣ View Records
1. Open **Admin** dashboard
2. See all attendance records
3. Search or filter as needed
4. Export to CSV

---

## Troubleshooting

### Camera Permission Denied
- Allow camera access in browser settings
- Try Chrome or Firefox
- Check if another app is using camera

### Face Not Recognized
- Ensure good lighting
- Look directly at camera
- Remove glasses/masks
- Be in the same position as registration

### Installation Failed
```bash
# Install cmake first (Windows users)
pip install cmake

# Then install other requirements
pip install -r requirements.txt
```

---

## Tips for Best Results

✅ **DO**:
- Use good lighting
- Face camera directly
- Keep neutral expression
- Use same conditions for registration and attendance

❌ **DON'T**:
- Use in dark rooms
- Cover your face
- Look away from camera
- Change appearance drastically

---

## System Requirements

- **OS**: Windows 10/11, macOS 10.14+, Linux (Ubuntu 18.04+)
- **Python**: 3.8 or higher
- **RAM**: 4GB minimum
- **Camera**: Any USB or built-in webcam
- **Browser**: Chrome, Firefox, Edge (latest versions)

---

## Demo Credentials

**Note**: This system uses face recognition only. No username/password required!

Simply register your face and use it for attendance marking.

---

## Support

If you encounter issues:
1. Check the main README.md
2. Review troubleshooting section
3. Ensure all dependencies are installed
4. Try restarting the application

---

**Ready to start? Run `python app.py` and visit `http://localhost:5000`** 🎉
