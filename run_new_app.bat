@echo off
echo ========================================
echo    Video Silence Remover - New App
echo ========================================
echo.
echo تشغيل المشروع الجديد مع واجهة HTML
echo.
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
pause
