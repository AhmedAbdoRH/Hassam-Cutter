@echo off
echo ====================================
echo  Video Silence Remover - Final Build
echo ====================================

:: Check if Python is installed
where python >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.7 or later from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo [1/7] Creating virtual environment...
python -m venv venv
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to create virtual environment
    pause
    exit /b 1
)

:: Activate the virtual environment
call venv\Scripts\activate

:: Install required packages
echo [2/7] Upgrading pip and setuptools...
python -m pip install --upgrade pip setuptools wheel
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to upgrade packages
    pause
    exit /b 1
)

echo [3/7] Installing required packages...
pip install -r requirements.txt
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to install requirements
    pause
    exit /b 1
)

echo [4/7] Installing additional dependencies...
pip install numpy==1.24.3 scipy==1.10.1 librosa==0.10.1 soundfile==0.12.1 tqdm==4.65.0
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to install core dependencies
    pause
    exit /b 1
)

echo [5/7] Installing GUI dependencies...
pip install customtkinter==5.2.1 Pillow==10.0.0
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to install GUI dependencies
    pause
    exit /b 1
)

echo [6/7] Installing PyInstaller...
pip install pyinstaller==5.13.0
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to install PyInstaller
    pause
    exit /b 1
)

:: Create a hook file for PyInstaller
echo [7/7] Creating PyInstaller hook file...
echo import sys > hook-aifc.py
echo import os >> hook-aifc.py
echo from PyInstaller.utils.hooks import copy_metadata >> hook-aifc.py
echo datas = copy_metadata('soundfile') >> hook-aifc.py

:: Build the executable
echo.
echo ====================================
echo  Building Executable...
echo  This may take 5-10 minutes. Please wait...
echo ====================================
echo.

python -m PyInstaller ^
    --name VideoSilenceRemover ^
    --onefile ^
    --windowed ^
    --noconfirm ^
    --clean ^
    --additional-hooks-dir=. ^
    --hidden-import pkg_resources.py2_warn ^
    --hidden-import pkg_resources.markers ^
    --hidden-import setuptools ^
    --hidden-import setuptools.version ^
    --hidden-import pkg_resources._vendor.packaging ^
    --hidden-import pkg_resources._vendor.packaging.version ^
    --hidden-import pkg_resources._vendor.packaging.specifiers ^
    --hidden-import pkg_resources._vendor.packaging.requirements ^
    --hidden-import aifc ^
    --hidden-import wave ^
    --hidden-import librosa ^
    --hidden-import moviepy ^
    --hidden-import customtkinter ^
    --hidden-import soundfile ^
    --hidden-import scipy ^
    --hidden-import numpy ^
    --hidden-import tqdm ^
    --add-data "venv/Lib/site-packages/soundfile.py;." ^
    --add-data "venv/Lib/site-packages/_soundfile.py;." ^
    --add-data "venv/Lib/site-packages/_soundfile_data;." ^
    gui.py

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ====================================
    echo  Build completed successfully!
    echo ====================================
    echo.
    echo The executable has been created at:
    echo %cd%\dist\VideoSilenceRemover.exe
    echo.
    echo You can now distribute this file to other Windows computers.
    echo Note: The first run may take a while as it extracts all dependencies.
) else (
    echo.
    echo ====================================
    echo  Build failed!
    echo ====================================
    echo.
    echo Please check the error messages above and try again.
    echo If the problem persists, you may need to:
    echo 1. Install Microsoft Visual C++ Build Tools
    echo 2. Install Windows 10 SDK
    echo 3. Make sure Python is added to PATH
)

pause
