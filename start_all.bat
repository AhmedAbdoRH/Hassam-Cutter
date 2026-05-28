@echo off
echo ========================================
echo    Video Silence Remover - Full Stack
echo ========================================
echo.
echo هذا الملف سيشغل:
echo 1. الـ API (FastAPI)
echo 2. واجهة المستخدم (Streamlit)
echo.
echo تأكد من تثبيت جميع المتطلبات أولاً:
echo pip install -r requirements.txt
echo.
pause
echo.
echo تشغيل الـ API...
start "API Server" cmd /k "uvicorn app:app --reload --host 0.0.0.0 --port 8000"
echo.
echo انتظار 5 ثواني لبدء الـ API...
timeout /t 5 /nobreak >nul
echo.
echo تشغيل واجهة المستخدم...
start "Streamlit UI" cmd /k "streamlit run ui.py"
echo.
echo ========================================
echo تم تشغيل النظام بنجاح!
echo.
echo الـ API: http://localhost:8000
echo الواجهة: http://localhost:8501
echo.
echo اضغط أي مفتاح للخروج...
pause >nul
