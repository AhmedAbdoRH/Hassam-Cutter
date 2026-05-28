@echo off
echo ====================================
echo  Simple Video Silence Remover Build
echo ====================================

echo [1/6] Creating virtual environment...
python -m venv venv
call venv\Scripts\activate

if %ERRORLEVEL% NEQ 0 (
    echo Failed to create virtual environment
    pause
    exit /b 1
)

echo [2/6] Upgrading pip and setuptools...
python -m pip install --upgrade pip setuptools wheel

if %ERRORLEVEL% NEQ 0 (
    echo Failed to update packages
    pause
    exit /b 1
)

echo [3/6] Installing required packages...
pip install -r requirements.txt

if %ERRORLEVEL% NEQ 0 (
    echo Failed to install requirements
    pause
    exit /b 1
)

echo [4/6] Installing PyInstaller...
pip install pyinstaller

if %ERRORLEVEL% NEQ 0 (
    echo Failed to install PyInstaller
    pause
    exit /b 1
)

echo [5/6] Cleaning up previous builds...
if exist "build" rmdir /s /q build
if exist "dist" rmdir /s /q dist
if exist "VideoSilenceRemover.spec" del /f /q VideoSilenceRemover.spec


echo [6/6] Building executable (this may take 5-10 minutes)...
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
    --hidden-import aifc ^
    --hidden-import wave ^
    --hidden-import librosa ^
    --hidden-import moviepy ^
    --hidden-import customtkinter ^
    --hidden-import soundfile ^
    --hidden-import scipy ^
    --hidden-import numpy ^
    --hidden-import tqdm ^
    gui.py

if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Build failed. Check the error messages above.
    pause
    exit /b 1
)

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
echo.
pause
