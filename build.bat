@echo off
setlocal enabledelayedexpansion

echo ====================================
echo  Video Silence Remover - Build Tool
echo ====================================

echo [*] Checking Python installation...
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.7 or later from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [*] Installing/Upgrading required packages...
python -m pip install --upgrade pip
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to upgrade pip
    pause
    exit /b 1
)

pip install pyinstaller numpy scipy librosa moviepy customtkinter soundfile tqdm
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to install required packages
    pause
    exit /b 1
)

echo [*] Cleaning up previous builds...
if exist "build" rmdir /s /q build
if exist "dist" rmdir /s /q dist
if exist "VideoSilenceRemover.spec" del /f /q VideoSilenceRemover.spec

echo [*] Building executable (this may take several minutes)...
python -m PyInstaller ^
    --name VideoSilenceRemover ^
    --onefile ^
    --windowed ^
    --noconfirm ^
    --clean ^
    --add-data "requirements.txt;." ^
    --hidden-import pkg_resources.py2_warn ^
    --hidden-import pkg_resources.markers ^
    --hidden-import setuptools ^
    --hidden-import setuptools.version ^
    --hidden-import pkg_resources._vendor.packaging ^
    --hidden-import pkg_resources._vendor.packaging.version ^
    --hidden-import pkg_resources._vendor.packaging.specifiers ^
    --hidden-import pkg_resources._vendor.packaging.requirements ^
    --hidden-import librosa ^
    --hidden-import moviepy ^
    --hidden-import customtkinter ^
    --hidden-import soundfile ^
    --hidden-import scipy ^
    --hidden-import numpy ^
    --hidden-import tqdm ^
    "gui.py"

if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Build failed. Check the error messages above.
    pause
    exit /b 1
)

echo [*] Build completed successfully!
echo.
echo Executable created at: %cd%\dist\VideoSilenceRemover.exe
echo.
echo You can now distribute the executable file to other Windows computers.
echo Note: The first run may take a while as it extracts all dependencies.
echo.
pause
