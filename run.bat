@echo off
chcp 65001 >nul
cls

echo ====================================
echo  Video Silence Remover - Easy Launcher
echo ====================================

:start
cls
echo === Video Silence Remover - Easy Mode ===
echo.
echo 1. إزالة الصمت من فيديو (Remove Silence from Video)
echo 2. تعليمات (Instructions)
echo 3. خروج (Exit)
echo.
set /p choice=اختر رقم الإجراء المطلوب (Select an option): 

if "%choice%"=="1" goto remove_silence
if "%choice%"=="2" goto show_help
if "%choice%"=="3" exit /b

echo.
echo خطأ: اختيار غير صحيح (Invalid choice)
timeout /t 2 >nul
goto start

:remove_silence
cls
echo === إزالة الصمت من فيديو ===
echo.

:: Check if input file exists
:get_input_file
set "input_file="
set /p "input_file=أدخل مسار ملف الفيديو (أو اسحبه إلى هنا): "
if "%input_file%"=="" (
    echo لم يتم إدخال مسار الملف (No file path entered)
    timeout /t 2 >nul
    goto get_input_file
)

:: Remove quotes if present
set "input_file=%input_file:"=%"

if not exist "%input_file%" (
    echo خطأ: الملف غير موجود (File not found): %input_file%
    timeout /t 3 >nul
    goto get_input_file
)

:: Set output file
set "output_file=%~dp1%~n1_no_silence%~x1"
set "output_file=%output_file:"=%"

:: Get silence threshold
:get_threshold
set "threshold=-40"
set /p "threshold=أدخل حساسية الكشف عن الصمت (Default -40, أقل = أكثر حساسية): "
if "%threshold%"=="" set "threshold=-40"

echo.
echo ====================================
echo تفاصيل المعالجة (Processing Details):
echo ====================================
echo الملف الأصلي (Input File): %input_file%
echo الملف النهائي (Output File): %output_file%
echo عتبة الصمت (Silence Threshold): %threshold% dB
echo.
echo جاري المعالجة، يرجى الانتظار... (Processing, please wait...)
echo.

:: Run the script
python "%~dp0silence_remover.py" "%input_file%" "%output_file%" --threshold %threshold%

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ====================================
    echo تمت المعالجة بنجاح! (Processing completed successfully!)
    echo الملف النهائي: %output_file%
    echo ====================================
) else (
    echo.
    echo ====================================
    echo حدث خطأ أثناء المعالجة (An error occurred during processing)
    echo ====================================
)

pause
goto start

:show_help
cls
echo === التعليمات (Instructions) ===
echo.
echo 1. اختر "1" لإزالة الصمت من فيديو
echo 2. أدخل مسار ملف الفيديو (أو اسحبه إلى نافذة الأوامر)
echo 3. أدخل عتبة الصمت (الافتراضي: -40)
echo    - قيم أقل (مثل -50) تجعل الكشف أكثر حساسية
echo    - قيم أعلى (مثل -30) تجعل الكشف أقل حساسية
echo 4. انتظر حتى تنتهي المعالجة
echo.
echo الملف النهائي سيحفظ في نفس مجلد الملف الأصلي مع إضافة "_no_silence"
echo.
pause
goto start
