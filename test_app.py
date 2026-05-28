#!/usr/bin/env python3
"""
اختبار بسيط للتأكد من عمل التطبيق الجديد
"""

import requests
import time

def test_app():
    """اختبار التطبيق"""
    base_url = "http://localhost:8000"
    
    print("🔍 اختبار التطبيق الجديد...")
    print("=" * 50)
    
    # اختبار الصفحة الرئيسية
    try:
        print("1. اختبار الصفحة الرئيسية...")
        response = requests.get(f"{base_url}/", timeout=5)
        if response.status_code == 200:
            print("   ✅ الصفحة الرئيسية تعمل")
            if "Video Silence Remover" in response.text:
                print("   ✅ العنوان موجود في الصفحة")
            else:
                print("   ⚠️  العنوان غير موجود")
        else:
            print(f"   ❌ خطأ: {response.status_code}")
    except Exception as e:
        print(f"   ❌ خطأ في الاتصال: {e}")
    
    # اختبار حالة الـ API
    try:
        print("\n2. اختبار حالة الـ API...")
        response = requests.get(f"{base_url}/api/status", timeout=5)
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
        response = requests.post(f"{base_url}/remove-silence", timeout=5)
        if response.status_code == 422:  # Validation error expected
            print("   ✅ endpoint المعالجة يعمل (يتوقع ملف)")
        else:
            print(f"   ⚠️  استجابة غير متوقعة: {response.status_code}")
    except Exception as e:
        print(f"   ❌ خطأ في endpoint المعالجة: {e}")
    
    print("\n" + "=" * 50)
    print("🎉 انتهى الاختبار!")
    print(f"🌐 يمكنك الوصول للتطبيق على: {base_url}")

if __name__ == "__main__":
    test_app()
