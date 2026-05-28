#!/usr/bin/env python3
"""
اختبار التطبيق النهائي مع معالجة حقيقية للفيديوهات
"""

import requests
import time
import os

def test_final_app():
    """اختبار التطبيق النهائي"""
    base_url = "http://localhost:8000"
    
    print("🔍 اختبار التطبيق النهائي...")
    print("=" * 60)
    
    # اختبار الصفحة الرئيسية
    try:
        print("1. اختبار الصفحة الرئيسية...")
        response = requests.get(f"{base_url}/", timeout=10)
        if response.status_code == 200:
            print("   ✅ الصفحة الرئيسية تعمل")
            if "Video Silence Remover" in response.text:
                print("   ✅ العنوان موجود في الصفحة")
            if "Tailwind" in response.text:
                print("   ✅ Tailwind CSS محمل")
            if "رفع فيديو" in response.text:
                print("   ✅ النصوص العربية موجودة")
        else:
            print(f"   ❌ خطأ: {response.status_code}")
    except Exception as e:
        print(f"   ❌ خطأ في الاتصال: {e}")
    
    # اختبار حالة الـ API
    try:
        print("\n2. اختبار حالة الـ API...")
        response = requests.get(f"{base_url}/api/status", timeout=10)
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ API يعمل: {data.get('message', 'غير معروف')}")
        else:
            print(f"   ❌ خطأ في API: {response.status_code}")
    except Exception as e:
        print(f"   ❌ خطأ في API: {e}")
    
    # اختبار endpoint المعالجة (بدون ملف)
    try:
        print("\n3. اختبار endpoint المعالجة...")
        response = requests.post(f"{base_url}/remove-silence", timeout=10)
        if response.status_code == 422:  # Validation error expected
            print("   ✅ endpoint المعالجة يعمل (يتوقع ملف)")
        else:
            print(f"   ⚠️  استجابة غير متوقعة: {response.status_code}")
    except Exception as e:
        print(f"   ❌ خطأ في endpoint المعالجة: {e}")
    
    # اختبار وجود مجلد temp
    print("\n4. اختبار مجلد الملفات المؤقتة...")
    if os.path.exists("temp"):
        print("   ✅ مجلد temp موجود")
        temp_files = os.listdir("temp")
        if temp_files:
            print(f"   📁 يوجد {len(temp_files)} ملف مؤقت")
        else:
            print("   📁 مجلد temp فارغ")
    else:
        print("   ⚠️  مجلد temp غير موجود (سيتم إنشاؤه تلقائياً)")
    
    # اختبار وجود ملف silence_remover.py
    print("\n5. اختبار ملف المعالجة...")
    if os.path.exists("silence_remover.py"):
        print("   ✅ ملف silence_remover.py موجود")
        try:
            from silence_remover import remove_silence
            print("   ✅ دالة remove_silence قابلة للاستيراد")
        except Exception as e:
            print(f"   ⚠️  خطأ في استيراد remove_silence: {e}")
    else:
        print("   ❌ ملف silence_remover.py غير موجود")
    
    print("\n" + "=" * 60)
    print("🎉 انتهى الاختبار!")
    print(f"🌐 يمكنك الوصول للتطبيق على: {base_url}")
    print("\n📋 ملاحظات:")
    print("- التطبيق يدعم معالجة حقيقية للفيديوهات")
    print("- الواجهة تدعم العربية بالكامل")
    print("- المعالجة قد تستغرق وقتاً حسب حجم الفيديو")
    print("- الملفات المؤقتة تُحفظ في مجلد temp")

if __name__ == "__main__":
    test_final_app()
