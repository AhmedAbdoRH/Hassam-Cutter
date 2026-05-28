@echo off
echo تشغيل Video Silence Remover API...
echo.
echo تأكد من تفعيل البيئة الافتراضية أولاً
echo.
python -m uvicorn app:app --reload --host 0.0.0.0 --port 8000
pause
