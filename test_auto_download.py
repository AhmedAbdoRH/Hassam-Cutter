#!/usr/bin/env python3
"""
اختبار ميزة التحميل التلقائي
"""

import requests
import time
import os

def test_auto_download():
    """اختبار ميزة التحميل التلقائي"""
    base_url = "http://localhost:8000"
    
    print("🔍 اختبار ميزة التحميل التلقائي...")
    print("=" * 60)
    
    # اختبار الصفحة الرئيسية
    try:
        print("1. اختبار الصفحة الرئيسية...")
        response = requests.get(f"{base_url}/", timeout=10)
        if response.status_code == 200:
            print("   ✅ الصفحة الرئيسية تعمل")
            
            # فحص وجود عناصر التحميل التلقائي
            if "autoDownloadMessage" in response.text:
                print("   ✅ عنصر رسالة التحميل التلقائي موجود")
            else:
                print("   ❌ عنصر رسالة التحميل التلقائي غير موجود")
                
            if "جاري تحميل الملف تلقائياً" in response.text:
                print("   ✅ نص التحميل التلقائي موجود")
            else:
                print("   ❌ نص التحميل التلقائي غير موجود")
                
            if "تحميل الفيديو المعالج مرة أخرى" in response.text:
                print("   ✅ زر التحميل الاحتياطي موجود")
            else:
                print("   ❌ زر التحميل الاحتياطي غير موجود")
        else:
            print(f"   ❌ خطأ: {response.status_code}")
    except Exception as e:
        print(f"   ❌ خطأ في الاتصال: {e}")
    
    # اختبار API response مع download_url
    print("\n2. اختبار API response...")
    try:
        # إنشاء ملف فيديو وهمي للاختبار
        test_file_path = "temp/test_video.mp4"
        if not os.path.exists("temp"):
            os.makedirs("temp")
        
        # إنشاء ملف وهمي صغير
        with open(test_file_path, "wb") as f:
            f.write(b"fake video content for testing")
        
        print("   📁 تم إنشاء ملف اختبار وهمي")
        
        # اختبار رفع الملف
        with open(test_file_path, "rb") as f:
            files = {"file": ("test_video.mp4", f, "video/mp4")}
            response = requests.post(f"{base_url}/remove-silence", files=files, timeout=30)
        
        if response.status_code == 200:
            data = response.json()
            print("   ✅ API يعمل بشكل صحيح")
            
            if "download_url" in data:
                print("   ✅ download_url موجود في الاستجابة")
                print(f"   📥 رابط التحميل: {data['download_url']}")
            else:
                print("   ❌ download_url غير موجود في الاستجابة")
                
            if "output_filename" in data:
                print(f"   📁 اسم الملف: {data['output_filename']}")
            else:
                print("   ❌ output_filename غير موجود")
        else:
            print(f"   ❌ خطأ في API: {response.status_code}")
            print(f"   📝 التفاصيل: {response.text}")
        
        # تنظيف ملف الاختبار
        if os.path.exists(test_file_path):
            os.remove(test_file_path)
            print("   🗑️  تم حذف ملف الاختبار")
            
    except Exception as e:
        print(f"   ❌ خطأ في اختبار API: {e}")
    
    # اختبار endpoint التحميل
    print("\n3. اختبار endpoint التحميل...")
    try:
        # البحث عن ملف معالج موجود
        temp_files = os.listdir("temp") if os.path.exists("temp") else []
        processed_files = [f for f in temp_files if f.startswith("processed_")]
        
        if processed_files:
            test_filename = processed_files[0]
            print(f"   📁 اختبار تحميل: {test_filename}")
            
            response = requests.get(f"{base_url}/download/{test_filename}", timeout=10)
            if response.status_code == 200:
                print("   ✅ endpoint التحميل يعمل")
                print(f"   📊 حجم الملف: {len(response.content)} بايت")
            else:
                print(f"   ❌ خطأ في التحميل: {response.status_code}")
        else:
            print("   ⚠️  لا توجد ملفات معالجة للاختبار")
            
    except Exception as e:
        print(f"   ❌ خطأ في اختبار التحميل: {e}")
    
    print("\n" + "=" * 60)
    print("🎉 انتهى اختبار التحميل التلقائي!")
    print(f"🌐 يمكنك الوصول للتطبيق على: {base_url}")
    print("\n📋 ملاحظات:")
    print("- التحميل التلقائي يحدث بعد ثانية واحدة من انتهاء المعالجة")
    print("- يظهر مؤشر تحميل مع رسالة واضحة")
    print("- زر التحميل الاحتياطي متاح للاستخدام المتكرر")
    print("- التجربة محسنة وسلسة للمستخدم")

if __name__ == "__main__":
    test_auto_download()
