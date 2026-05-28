# Video Silence Remover API

API لمعالجة الفيديوهات وإزالة الصمت منها باستخدام FastAPI.

## التثبيت والتشغيل

### 1. تثبيت المتطلبات
```bash
pip install -r requirements.txt
```

### 2. تشغيل الـ API
```bash
uvicorn app:app --reload
```

أو استخدم الملف الجاهز:
```bash
run_api.bat
```

### 3. الوصول للـ API
- العنوان: `http://localhost:8000`
- الوثائق التفاعلية: `http://localhost:8000/docs`
- الوثائق البديلة: `http://localhost:8000/redoc`

## الاستخدام

### Endpoint: `/process-video/`

**الطريقة:** POST  
**الوصف:** معالجة فيديو لإزالة الصمت منه

**المعاملات:**
- `file`: ملف فيديو (UploadFile)

**الاستجابة الناجحة:**
```json
{
  "message": "تمت معالجة الفيديو بنجاح",
  "output_filename": "processed_video.mp4",
  "output_path": "temp/processed_video.mp4"
}
```

**أمثلة الاستخدام:**

#### باستخدام curl:
```bash
curl -X POST "http://localhost:8000/process-video/" \
     -H "accept: application/json" \
     -H "Content-Type: multipart/form-data" \
     -F "file=@video.mp4"
```

#### باستخدام Python:
```python
import requests

url = "http://localhost:8000/process-video/"
files = {"file": open("video.mp4", "rb")}
response = requests.post(url, files=files)
print(response.json())
```

## الملفات

- `app.py`: ملف الـ API الرئيسي
- `silence_remover.py`: مكتبة معالجة الفيديو
- `temp/`: مجلد الملفات المؤقتة (يتم إنشاؤه تلقائياً)
- `requirements.txt`: متطلبات المشروع

## ملاحظات

- يتم حفظ الفيديو المعالج في مجلد `temp` مع إضافة `processed_` قبل اسم الملف الأصلي
- يتم حذف الملف الأصلي المؤقت بعد المعالجة الناجحة
- في حالة حدوث خطأ، يتم تنظيف جميع الملفات المؤقتة تلقائياً
