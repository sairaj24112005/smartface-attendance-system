#!/usr/bin/env python3
"""
Face Recognition Attendance System - Installation Verification Script
Run this script to verify all dependencies are properly installed
"""

import sys

def check_python_version():
    """Check if Python version is 3.8 or higher"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✅ Python version: {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"❌ Python version: {version.major}.{version.minor}.{version.micro} (Required: 3.8+)")
        return False

def check_dependencies():
    """Check if all required packages are installed"""
    dependencies = {
        'flask': 'Flask',
        'face_recognition': 'face_recognition',
        'numpy': 'numpy',
        'PIL': 'Pillow',
        'sqlite3': 'sqlite3 (built-in)',
    }
    
    all_installed = True
    
    for module, package_name in dependencies.items():
        try:
            if module == 'PIL':
                __import__('PIL')
            else:
                __import__(module)
            print(f"✅ {package_name} installed")
        except ImportError:
            print(f"❌ {package_name} NOT installed")
            all_installed = False
    
    return all_installed

def check_project_structure():
    """Check if all required files and folders exist"""
    import os
    
    required_files = [
        'app.py',
        'requirements.txt',
        'README.md',
        'templates/base.html',
        'templates/index.html',
        'templates/register.html',
        'templates/attendance.html',
        'templates/admin.html',
        'static/css/style.css',
        'static/js/main.js',
    ]
    
    all_present = True
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path} NOT FOUND")
            all_present = False
    
    return all_present

def main():
    """Run all verification checks"""
    print("=" * 60)
    print("Face Recognition Attendance System - Installation Check")
    print("=" * 60)
    print()
    
    print("1. Checking Python Version...")
    print("-" * 60)
    python_ok = check_python_version()
    print()
    
    print("2. Checking Dependencies...")
    print("-" * 60)
    deps_ok = check_dependencies()
    print()
    
    print("3. Checking Project Structure...")
    print("-" * 60)
    structure_ok = check_project_structure()
    print()
    
    print("=" * 60)
    if python_ok and deps_ok and structure_ok:
        print("✅ ALL CHECKS PASSED!")
        print("=" * 60)
        print()
        print("🚀 You're ready to run the application!")
        print("   Run: python app.py")
        print("   Then open: http://localhost:5000")
        return 0
    else:
        print("❌ SOME CHECKS FAILED")
        print("=" * 60)
        print()
        print("Please fix the issues above before running the application.")
        print("For help, check README.md or QUICKSTART.md")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
