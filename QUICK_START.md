# دليل البدء السريع - Video Silence Remover API

## التشغيل السريع

### 1. تشغيل الـ API
```bash
# الطريقة الأولى: استخدام الملف الجاهز
run_api.bat

# الطريقة الثانية: تشغيل مباشر
uvicorn app:app --reload
```

### 2. الوصول للـ API
- **الرئيسي:** http://localhost:8000
- **الوثائق:** http://localhost:8000/docs
- **الوثائق البديلة:** http://localhost:8000/redoc

### 3. اختبار الـ API
```bash
# اختبار بسيط
curl http://localhost:8000/

# رفع فيديو للمعالجة
curl -X POST "http://localhost:8000/process-video/" -F "file=@video.mp4"
```

## الملفات المهمة

- `app.py` - ملف الـ API الرئيسي
- `run_api.bat` - ملف تشغيل سريع
- `temp/` - مجلد الملفات المؤقتة (يتم إنشاؤه تلقائياً)
- `API_README.md` - دليل مفصل للـ API

## ملاحظات

- يتم حفظ الفيديو المعالج في مجلد `temp` مع إضافة `processed_` قبل اسم الملف
- الـ API يدعم جميع أنواع الفيديوهات
- يتم تنظيف الملفات المؤقتة تلقائياً بعد المعالجة
