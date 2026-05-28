# Video Silence Remover - دليل النشر والتشغيل

## 🚀 نظرة عامة

هذا المشروع عبارة عن خدمة أونلاين لإزالة الصمت من الفيديوهات مع واجهة ويب جميلة. يتضمن:

- **FastAPI API** (Port 8000) - لمعالجة الفيديوهات
- **Streamlit UI** (Port 8501) - واجهة المستخدم
- **Docker Support** - للتشغيل في الحاويات
- **File Size Limits** - حد أقصى 50MB للفيديوهات

## 📋 المتطلبات

### للتشغيل المحلي:
- Python 3.11+
- Docker & Docker Compose
- 4GB RAM (أو أكثر)
- 10GB مساحة قرص

### للخادم:
- Ubuntu 20.04+ أو CentOS 8+
- Docker & Docker Compose
- 8GB RAM (أو أكثر)
- 50GB مساحة قرص

## 🐳 التشغيل باستخدام Docker

### 1. بناء الصورة

```bash
# بناء صورة Docker
docker build -t video-silence-remover .

# أو استخدام docker-compose
docker-compose build
```

### 2. تشغيل الخدمة

```bash
# تشغيل باستخدام Docker Compose (مستحسن)
docker-compose up -d

# أو تشغيل مباشر
docker run -d \
  --name video-silence-remover \
  -p 8000:8000 \
  -p 8501:8501 \
  -v $(pwd)/temp:/app/temp \
  video-silence-remover
```

### 3. الوصول للخدمات

- **FastAPI API:** http://localhost:8000
- **Streamlit UI:** http://localhost:8501
- **API Documentation:** http://localhost:8000/docs
- **Health Check:** http://localhost:8000/health

## 🔧 التشغيل المحلي (بدون Docker)

### 1. إعداد البيئة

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

### 2. تثبيت ffmpeg

#### Windows:
```bash
# باستخدام Chocolatey
choco install ffmpeg

# أو تحميل من الموقع الرسمي
# https://ffmpeg.org/download.html
```

#### Ubuntu/Debian:
```bash
sudo apt update
sudo apt install ffmpeg
```

#### CentOS/RHEL:
```bash
sudo yum install epel-release
sudo yum install ffmpeg
```

### 3. تشغيل الخدمات

```bash
# تشغيل FastAPI
uvicorn app:app --host 0.0.0.0 --port 8000

# في terminal منفصل - تشغيل Streamlit
streamlit run ui.py --server.port 8501
```

## 🌐 النشر على الخادم

### 1. إعداد الخادم

```bash
# تحديث النظام
sudo apt update && sudo apt upgrade -y

# تثبيت Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# تثبيت Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

### 2. رفع المشروع

```bash
# نسخ المشروع
git clone <your-repo-url>
cd video-silence-remover

# أو رفع الملفات يدوياً
scp -r . user@server:/path/to/project
```

### 3. تشغيل الخدمة

```bash
# تشغيل في الخلفية
docker-compose up -d

# مراقبة السجلات
docker-compose logs -f

# إيقاف الخدمة
docker-compose down
```

### 4. إعداد Nginx (اختياري)

```nginx
# /etc/nginx/sites-available/video-silence-remover
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8501;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /api/ {
        proxy_pass http://localhost:8000/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## 📊 مراقبة الخدمة

### فحص الحالة

```bash
# فحص حالة الحاويات
docker-compose ps

# فحص السجلات
docker-compose logs video-silence-remover

# فحص استخدام الموارد
docker stats video-silence-remover
```

### Health Check

```bash
# فحص صحة API
curl http://localhost:8000/health

# فحص Streamlit
curl http://localhost:8501
```

## 🔧 إعدادات متقدمة

### متغيرات البيئة

```bash
# في ملف .env
MAX_FILE_SIZE=52428800  # 50MB
TEMP_DIR=/app/temp
LOG_LEVEL=INFO
```

### تحسين الأداء

```yaml
# في docker-compose.yml
services:
  video-silence-remover:
    deploy:
      resources:
        limits:
          memory: 4G
          cpus: '2.0'
        reservations:
          memory: 2G
          cpus: '1.0'
```

## 🛠️ استكشاف الأخطاء

### مشاكل شائعة

#### 1. خطأ في ffmpeg
```bash
# التحقق من تثبيت ffmpeg
ffmpeg -version

# إعادة بناء الصورة
docker-compose build --no-cache
```

#### 2. خطأ في الذاكرة
```bash
# زيادة حد الذاكرة
docker run --memory=4g video-silence-remover
```

#### 3. خطأ في المنافذ
```bash
# فحص المنافذ المستخدمة
netstat -tulpn | grep :8000
netstat -tulpn | grep :8501
```

### السجلات

```bash
# عرض سجلات التطبيق
docker-compose logs -f video-silence-remover

# عرض سجلات FastAPI فقط
docker-compose logs -f video-silence-remover | grep "uvicorn"

# عرض سجلات Streamlit فقط
docker-compose logs -f video-silence-remover | grep "streamlit"
```

## 📈 مراقبة الأداء

### استخدام الموارد

```bash
# مراقبة استخدام CPU والذاكرة
htop

# مراقبة استخدام القرص
df -h

# مراقبة الشبكة
iftop
```

### تحسين الأداء

1. **زيادة الذاكرة** للحاويات
2. **استخدام SSD** للتخزين
3. **تحسين إعدادات ffmpeg**
4. **استخدام CDN** للملفات الثابتة

## 🔒 الأمان

### إعدادات الأمان

```bash
# تشغيل كـ non-root user
docker run --user 1000:1000 video-silence-remover

# تقييد الوصول للملفات
chmod 755 temp/
chmod 644 temp/*
```

### Firewall

```bash
# فتح المنافذ المطلوبة
sudo ufw allow 8000
sudo ufw allow 8501
sudo ufw enable
```

## 📝 الصيانة

### تنظيف دوري

```bash
# تنظيف الملفات المؤقتة
docker exec video-silence-remover rm -rf /app/temp/*

# تنظيف صور Docker القديمة
docker system prune -a
```

### النسخ الاحتياطي

```bash
# نسخ احتياطي للملفات
tar -czf backup-$(date +%Y%m%d).tar.gz temp/ logs/

# نسخ احتياطي لقاعدة البيانات (إذا كانت موجودة)
docker exec video-silence-remover pg_dump -U user dbname > backup.sql
```

## 🎉 الخلاصة

تم تجهيز المشروع بالكامل للنشر كخدمة أونلاين مع:

- ✅ **Docker Support** كامل
- ✅ **قيود حجم الملفات** (50MB)
- ✅ **مراقبة الصحة** والموارد
- ✅ **إعدادات الأمان** الأساسية
- ✅ **دليل شامل** للنشر والصيانة

**الخدمة جاهزة للنشر!** 🚀
