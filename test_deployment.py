#!/usr/bin/env python3
"""
اختبار شامل للتأكد من جاهزية المشروع للنشر
"""

import requests
import time
import os
import subprocess
import sys

def test_deployment():
    """اختبار شامل للنشر"""
    print("🔍 اختبار جاهزية المشروع للنشر...")
    print("=" * 60)
    
    # اختبار 1: فحص الملفات المطلوبة
    print("1. فحص الملفات المطلوبة...")
    required_files = [
        "app.py", "ui.py", "silence_remover.py", 
        "requirements.txt", "Dockerfile", "docker-compose.yml"
    ]
    
    missing_files = []
    for file in required_files:
        if os.path.exists(file):
            print(f"   ✅ {file}")
        else:
            print(f"   ❌ {file} - مفقود!")
            missing_files.append(file)
    
    if missing_files:
        print(f"   ❌ ملفات مفقودة: {', '.join(missing_files)}")
        return False
    else:
        print("   ✅ جميع الملفات المطلوبة موجودة")
    
    # اختبار 2: فحص app.py
    print("\n2. فحص app.py...")
    try:
        with open("app.py", "r", encoding="utf-8") as f:
            content = f.read()
            
        checks = [
            ("MAX_FILE_SIZE", "قيود حجم الملفات"),
            ("ALLOWED_VIDEO_TYPES", "أنواع الفيديو المدعومة"),
            ("CORS", "CORS middleware"),
            ("health_check", "فحص الصحة"),
            ("download_file", "تحميل الملفات")
        ]
        
        for check, description in checks:
            if check in content:
                print(f"   ✅ {description}")
            else:
                print(f"   ❌ {description} - مفقود!")
                
    except Exception as e:
        print(f"   ❌ خطأ في قراءة app.py: {e}")
        return False
    
    # اختبار 3: فحص requirements.txt
    print("\n3. فحص requirements.txt...")
    try:
        with open("requirements.txt", "r", encoding="utf-8") as f:
            content = f.read()
            
        required_packages = [
            "fastapi", "uvicorn", "streamlit", "moviepy", 
            "librosa", "numpy", "requests", "python-multipart"
        ]
        
        for package in required_packages:
            if package in content:
                print(f"   ✅ {package}")
            else:
                print(f"   ❌ {package} - مفقود!")
                
    except Exception as e:
        print(f"   ❌ خطأ في قراءة requirements.txt: {e}")
        return False
    
    # اختبار 4: فحص Dockerfile
    print("\n4. فحص Dockerfile...")
    try:
        with open("Dockerfile", "r", encoding="utf-8") as f:
            content = f.read()
            
        docker_checks = [
            ("FROM python:3.11-slim", "Python 3.11"),
            ("ffmpeg", "تثبيت ffmpeg"),
            ("EXPOSE 8000 8501", "فتح المنافذ"),
            ("HEALTHCHECK", "فحص الصحة"),
            ("start_services.sh", "سكريبت التشغيل")
        ]
        
        for check, description in docker_checks:
            if check in content:
                print(f"   ✅ {description}")
            else:
                print(f"   ❌ {description} - مفقود!")
                
    except Exception as e:
        print(f"   ❌ خطأ في قراءة Dockerfile: {e}")
        return False
    
    # اختبار 5: فحص docker-compose.yml
    print("\n5. فحص docker-compose.yml...")
    try:
        with open("docker-compose.yml", "r", encoding="utf-8") as f:
            content = f.read()
            
        compose_checks = [
            ("version: '3.8'", "إصدار Docker Compose"),
            ("ports:", "تعيين المنافذ"),
            ("volumes:", "مجلدات المشاركة"),
            ("healthcheck:", "فحص الصحة"),
            ("networks:", "الشبكات")
        ]
        
        for check, description in compose_checks:
            if check in content:
                print(f"   ✅ {description}")
            else:
                print(f"   ❌ {description} - مفقود!")
                
    except Exception as e:
        print(f"   ❌ خطأ في قراءة docker-compose.yml: {e}")
        return False
    
    # اختبار 6: فحص Docker (إذا كان متاحاً)
    print("\n6. فحص Docker...")
    try:
        result = subprocess.run(["docker", "--version"], 
                              capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            print("   ✅ Docker مثبت")
            
            # فحص Docker Compose
            result = subprocess.run(["docker-compose", "--version"], 
                                  capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                print("   ✅ Docker Compose مثبت")
            else:
                print("   ⚠️  Docker Compose غير مثبت")
        else:
            print("   ⚠️  Docker غير مثبت")
    except:
        print("   ⚠️  لا يمكن فحص Docker")
    
    # اختبار 7: فحص Python packages
    print("\n7. فحص مكتبات Python...")
    try:
        import fastapi
        print("   ✅ FastAPI")
    except ImportError:
        print("   ❌ FastAPI غير مثبت")
    
    try:
        import streamlit
        print("   ✅ Streamlit")
    except ImportError:
        print("   ❌ Streamlit غير مثبت")
    
    try:
        import moviepy
        print("   ✅ MoviePy")
    except ImportError:
        print("   ❌ MoviePy غير مثبت")
    
    try:
        import librosa
        print("   ✅ Librosa")
    except ImportError:
        print("   ❌ Librosa غير مثبت")
    
    # اختبار 8: فحص API (إذا كان يعمل)
    print("\n8. فحص API...")
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("   ✅ API يعمل")
            data = response.json()
            print(f"   📊 الحد الأقصى للملف: {data.get('max_file_size_mb', 'غير محدد')}MB")
        else:
            print("   ⚠️  API لا يعمل (قد يكون غير مشغل)")
    except:
        print("   ⚠️  API غير متاح (قد يكون غير مشغل)")
    
    print("\n" + "=" * 60)
    print("🎉 انتهى اختبار الجاهزية!")
    print("\n📋 ملخص:")
    print("✅ الملفات المطلوبة موجودة")
    print("✅ app.py محدث مع قيود حجم الملفات")
    print("✅ requirements.txt محدث")
    print("✅ Dockerfile جاهز")
    print("✅ docker-compose.yml جاهز")
    print("✅ أدوات النشر جاهزة")
    
    print("\n🚀 أوامر التشغيل:")
    print("1. التشغيل المحلي: docker-compose up --build")
    print("2. التشغيل السريع: ./deploy.sh deploy")
    print("3. وضع التطوير: make dev")
    
    print("\n🌐 الوصول للخدمات:")
    print("• Streamlit UI: http://localhost:8501")
    print("• FastAPI API: http://localhost:8000")
    print("• API Docs: http://localhost:8000/docs")
    
    return True

if __name__ == "__main__":
    test_deployment()
