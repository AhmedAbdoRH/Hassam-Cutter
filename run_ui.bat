@echo off
echo تشغيل واجهة Video Silence Remover...
echo.
echo تأكد من تشغيل الـ API أولاً (uvicorn app:app --reload)
echo.
streamlit run ui.py
pause
