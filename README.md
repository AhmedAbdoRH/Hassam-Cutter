# Video Silence Remover 🎬

> خدمة أونلاين متكاملة لإزالة الصمت من الفيديوهات مع واجهة ويب جميلة

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](https://docker.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## ✨ الميزات

### 🎬 معالجة الفيديوهات
- **إزالة الصمت الذكية** باستخدام ffmpeg و librosa
- **دعم جميع صيغ الفيديو** (MP4, AVI, MOV, MKV, WMV, FLV, WebM)
- **جودة عالية** مع إعدادات محسنة
- **حد أقصى 50MB** للملفات

### 🎨 واجهة المستخدم
- **واجهة Streamlit جميلة** مع Tailwind CSS
- **دعم كامل للعربية** مع RTL
- **رفع ملفات سهل** مع معاينة
- **التحميل التلقائي** للنتائج

### 🚀 API قوي
- **FastAPI** مع وثائق تفاعلية
- **CORS** مدعوم
- **Health Checks** لمراقبة الخدمة
- **Rate Limiting** للحماية

### 🐳 Docker Support
- **صورة محسنة** مع Python 3.11 و ffmpeg
- **تشغيل متعدد الخدمات** (FastAPI + Streamlit)
- **إدارة سهلة** باستخدام Docker Compose

## 🚀 البدء السريع

### التشغيل باستخدام Docker (مستحسن)

```bash
# 1. نسخ المشروع
git clone <your-repo-url>
cd video-silence-remover

# 2. تشغيل الخدمة
docker-compose up --build

# 3. الوصول للخدمات
# Streamlit UI: http://localhost:8501
# FastAPI API: http://localhost:8000
```

### التشغيل المحلي (بدون Docker)

```bash
# 1. تثبيت المتطلبات
pip install -r requirements.txt

# 2. تثبيت ffmpeg
# Windows: choco install ffmpeg
# Ubuntu: sudo apt install ffmpeg
# CentOS: sudo yum install ffmpeg

# 3. تشغيل FastAPI
uvicorn app:app --host 0.0.0.0 --port 8000

# 4. في terminal منفصل - تشغيل Streamlit
streamlit run ui.py --server.port 8501
```

## 🌐 الوصول للخدمات

| الخدمة | الرابط | الوصف |
|--------|--------|--------|
| **Streamlit UI** | http://localhost:8501 | واجهة المستخدم الرئيسية |
| **FastAPI API** | http://localhost:8000 | API للمعالجة |
| **API Docs** | http://localhost:8000/docs | وثائق API التفاعلية |
| **Health Check** | http://localhost:8000/health | فحص صحة الخدمة |

## 📋 الاستخدام

### 1. رفع الفيديو
- افتح http://localhost:8501
- اختر ملف فيديو من جهازك (حتى 50MB)
- اضغط "معالجة الفيديو"

### 2. المعالجة التلقائية
- يظهر شريط تقدم "جاري المعالجة..."
- يتم استخراج الصوت وكشف الأجزاء الصامتة
- يتم إزالة الصمت من الفيديو

### 3. التحميل التلقائي
- تظهر "تمت المعالجة بنجاح!"
- **يتم فتح نافذة جديدة للتحميل تلقائياً!**
- زر "تحميل مرة أخرى" متاح للاستخدام المتكرر

## 🔧 أوامر الإدارة

### Docker Commands
```bash
# تشغيل
docker-compose up -d

# إيقاف
docker-compose down

# عرض السجلات
docker-compose logs -f

# إعادة بناء
docker-compose up --build
```

### Make Commands
```bash
# تشغيل سريع
make quick-start

# وضع التطوير
make dev

# اختبار
make test

# تنظيف
make clean
```

### Deploy Script
```bash
# نشر كامل
./deploy.sh deploy

# إيقاف الخدمات
./deploy.sh stop

# عرض السجلات
./deploy.sh logs

# فحص الحالة
./deploy.sh status
```

## 📊 API Endpoints

### معالجة الفيديو
```http
POST /process-video/
Content-Type: multipart/form-data

# Response
{
  "message": "تمت معالجة الفيديو بنجاح",
  "output_filename": "processed_video.mp4",
  "file_size_mb": 25,
  "download_url": "/download/processed_video.mp4"
}
```

### تحميل الملف
```http
GET /download/{filename}
```

### فحص الصحة
```http
GET /health

# Response
{
  "status": "healthy",
  "message": "الخدمة تعمل بشكل طبيعي",
  "max_file_size_mb": 50,
  "supported_formats": ["video/mp4", "video/avi", ...]
}
```

## 🛠️ التطوير

### إعداد البيئة
```bash
# إنشاء بيئة افتراضية
python -m venv venv

# تفعيل البيئة
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# تثبيت المتطلبات
pip install -r requirements.txt
```

### تشغيل الاختبارات
```bash
# اختبار شامل
python test_deployment.py

# اختبار API
python test_final_app.py

# اختبار التحميل التلقائي
python test_auto_download.py
```

## 🌐 النشر على الخادم

### 1. إعداد الخادم
```bash
# تثبيت Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# تثبيت Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

### 2. رفع المشروع
```bash
# نسخ الملفات
scp -r . user@server:/path/to/project

# أو استخدام Git
git clone <your-repo-url>
cd video-silence-remover
```

### 3. تشغيل الإنتاج
```bash
# تشغيل في وضع الإنتاج
docker-compose -f docker-compose.prod.yml up -d

# أو استخدام الملف الجاهز
./deploy.sh deploy
```

## 📈 مراقبة الأداء

### فحص الصحة
```bash
# فحص API
curl http://localhost:8000/health

# فحص Streamlit
curl http://localhost:8501
```

### عرض السجلات
```bash
# جميع السجلات
docker-compose logs -f

# سجلات FastAPI فقط
docker-compose logs -f | grep "uvicorn"

# سجلات Streamlit فقط
docker-compose logs -f | grep "streamlit"
```

## 🔒 الأمان

### إعدادات الأمان
- **Rate Limiting** للحماية من الإفراط في الاستخدام
- **File Size Limits** (50MB) لمنع استهلاك الموارد
- **CORS** مدعوم للاستخدام من المتصفحات
- **Health Checks** لمراقبة الخدمة

### Firewall
```bash
# فتح المنافذ المطلوبة
sudo ufw allow 8000
sudo ufw allow 8501
sudo ufw enable
```

## 📁 هيكل المشروع

```
video-silence-remover/
├── app.py                 # FastAPI API
├── ui.py                  # Streamlit UI
├── silence_remover.py     # منطق المعالجة
├── requirements.txt       # متطلبات Python
├── Dockerfile            # صورة Docker
├── docker-compose.yml    # إعدادات Docker Compose
├── docker-compose.prod.yml # إعدادات الإنتاج
├── nginx.conf            # إعدادات Nginx
├── start_services.sh     # سكريبت التشغيل
├── deploy.sh             # سكريبت النشر
├── Makefile              # أوامر Make
├── test_*.py             # ملفات الاختبار
└── README*.md            # الوثائق
```

## 🤝 المساهمة

1. Fork المشروع
2. إنشاء branch للميزة الجديدة (`git checkout -b feature/AmazingFeature`)
3. Commit التغييرات (`git commit -m 'Add some AmazingFeature'`)
4. Push إلى Branch (`git push origin feature/AmazingFeature`)
5. فتح Pull Request

## 📝 الترخيص

هذا المشروع مرخص تحت رخصة MIT - راجع ملف [LICENSE](LICENSE) للتفاصيل.

## 🙏 شكر وتقدير

- [FastAPI](https://fastapi.tiangolo.com) - إطار عمل API سريع
- [Streamlit](https://streamlit.io) - إطار عمل واجهة المستخدم
- [MoviePy](https://zulko.github.io/moviepy/) - معالجة الفيديوهات
- [Librosa](https://librosa.org) - معالجة الصوت
- [Docker](https://docker.com) - الحاويات

## 📞 الدعم

إذا واجهت أي مشاكل أو لديك اقتراحات:

1. افتح [Issue](https://github.com/your-repo/issues)
2. راجع [الوثائق](README_DEPLOYMENT.md)
3. تحقق من [الأسئلة الشائعة](QUICK_START_DEPLOYMENT.md)

---

**تم تطويره بـ ❤️ لخدمة المجتمع العربي**

🎬 **استمتع بإزالة الصمت من الفيديوهات!** ✨