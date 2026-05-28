@echo off
echo ========================================
echo    Video Silence Remover - Final App
echo ========================================
echo.
echo التطبيق النهائي مع معالجة حقيقية للفيديوهات
echo.
echo الميزات:
echo - معالجة حقيقية لإزالة الصمت
echo - واجهة HTML جميلة مع Tailwind CSS
echo - دعم كامل للعربية
echo - API قوي ومستقر
echo.
echo تأكد من تثبيت المتطلبات:
echo pip install -r requirements.txt
echo.
pause
echo.
echo تشغيل التطبيق...
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
