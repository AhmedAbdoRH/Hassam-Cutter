image.png#!/usr/bin/env python3
"""
ملف تشغيل تطبيق Video Silence Remover GUI
"""
import sys
import os
import subprocess

def main():
    print("=" * 60)
    print("    🎬 Video Silence Remover - تطبيق سطح المكتب")
    print("=" * 60)
    print()
    
    # التحقق من وجود الملفات المطلوبة
    required_files = [
        "video_silence_remover_gui.py",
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
        print("🚀 تشغيل تطبيق سطح المكتب...")
        print("📱 واجهة المستخدم ستفتح في نافذة منفصلة")
        print()
        print("⏹️  لإيقاف التطبيق: أغلق النافذة أو اضغط Ctrl+C")
        print()
        
        # تشغيل التطبيق
        subprocess.run([sys.executable, "video_silence_remover_gui.py"])
        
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



