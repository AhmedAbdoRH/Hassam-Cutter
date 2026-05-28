#!/usr/bin/env python3
"""
ملف تشغيل التطبيق - Video Silence Remover
"""
import sys
import os
import subprocess

def main():
    print("=" * 50)
    print("    Video Silence Remover - تشغيل التطبيق")
    print("=" * 50)
    print()
    
    # التحقق من وجود الملفات المطلوبة
    required_files = [
        "app/main.py",
        "templates/index.html", 
        "silence_remover.py",
        "requirements.txt"
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("❌ ملفات مفقودة:")
        for file in missing_files:
            print(f"   - {file}")
        print()
        print("تأكد من أنك في المجلد الصحيح للمشروع.")
        return False
    
    print("✅ جميع الملفات المطلوبة موجودة")
    print()
    
    # محاولة تشغيل التطبيق
    try:
        print("🚀 تشغيل التطبيق...")
        print("📱 سيكون متاحاً على: http://localhost:8000")
        print("📚 الوثائق: http://localhost:8000/docs")
        print()
        print("⏹️  لإيقاف التطبيق: اضغط Ctrl+C")
        print()
        
        # تشغيل uvicorn
        cmd = [sys.executable, "-m", "uvicorn", "app.main:app", "--reload", "--host", "0.0.0.0", "--port", "8000"]
        subprocess.run(cmd)
        
    except KeyboardInterrupt:
        print()
        print("✅ تم إيقاف التطبيق بنجاح")
        return True
    except Exception as e:
        print(f"❌ خطأ في تشغيل التطبيق: {e}")
        print()
        print("🔧 حلول مقترحة:")
        print("   1. تأكد من تثبيت المتطلبات: pip install -r requirements.txt")
        print("   2. تأكد من وجود Python 3.8+")
        print("   3. تأكد من وجود ffmpeg في النظام")
        return False

if __name__ == "__main__":
    main()



