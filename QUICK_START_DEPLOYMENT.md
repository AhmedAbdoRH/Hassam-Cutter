# Video Silence Remover - البدء السريع للنشر

## 🚀 التشغيل السريع

### 1. التشغيل المحلي (Docker)

```bash
# بناء وتشغيل الخدمة
docker-compose up --build

# أو استخدام الملف الجاهز
./deploy.sh deploy
```

### 2. التشغيل المحلي (بدون Docker)

```bash
# تثبيت المتطلبات
pip install -r requirements.txt

# تشغيل FastAPI
uvicorn app:app --host 0.0.0.0 --port 8000

# في terminal منفصل - تشغيل Streamlit
streamlit run ui.py --server.port 8501
```

## 🌐 الوصول للخدمات

- **Streamlit UI:** http://localhost:8501
- **FastAPI API:** http://localhost:8000
- **API Documentation:** http://localhost:8000/docs
- **Health Check:** http://localhost:8000/health

## 📋 الميزات الجديدة

### ✅ قيود حجم الملفات
- **الحد الأقصى:** 50MB للفيديوهات
- **التحقق التلقائي** من حجم الملف
- **رسائل خطأ واضحة** عند تجاوز الحد

### ✅ Docker Support
- **صورة محسنة** مع Python 3.11 و ffmpeg
- **تشغيل متعدد الخدمات** (FastAPI + Streamlit)
- **إدارة سهلة** باستخدام Docker Compose

### ✅ إعدادات الإنتاج
- **Nginx** للتحسين والأمان
- **Health Checks** لمراقبة الخدمة
- **Rate Limiting** للحماية من الإفراط في الاستخدام

## 🔧 أوامر سريعة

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

## 📊 مراقبة الخدمة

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

## 🛠️ استكشاف الأخطاء

### مشاكل شائعة

#### 1. خطأ في المنافذ
```bash
# فحص المنافذ المستخدمة
netstat -tulpn | grep :8000
netstat -tulpn | grep :8501

# إيقاف الخدمات الأخرى
sudo lsof -ti:8000 | xargs kill -9
sudo lsof -ti:8501 | xargs kill -9
```

#### 2. خطأ في الذاكرة
```bash
# زيادة حد الذاكرة
docker run --memory=4g video-silence-remover
```

#### 3. خطأ في ffmpeg
```bash
# إعادة بناء الصورة
docker-compose build --no-cache
```

## 🎯 النشر على الخادم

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

## 📈 تحسين الأداء

### إعدادات Docker
```yaml
# في docker-compose.yml
services:
  video-silence-remover:
    deploy:
      resources:
        limits:
          memory: 4G
          cpus: '2.0'
```

### إعدادات Nginx
```nginx
# في nginx.conf
client_max_body_size 50M;
proxy_read_timeout 300s;
```

## 🔒 الأمان

### Firewall
```bash
# فتح المنافذ المطلوبة
sudo ufw allow 8000
sudo ufw allow 8501
sudo ufw enable
```

### SSL (اختياري)
```bash
# إعداد SSL certificates
sudo certbot --nginx -d your-domain.com
```

## 🎉 الخلاصة

تم تجهيز المشروع بالكامل للنشر مع:

- ✅ **Docker Support** كامل
- ✅ **قيود حجم الملفات** (50MB)
- ✅ **إعدادات الإنتاج** محسنة
- ✅ **مراقبة الصحة** والموارد
- ✅ **أدوات إدارة** سهلة
- ✅ **دليل شامل** للنشر

**الخدمة جاهزة للنشر!** 🚀

### 🚀 البدء الآن:
```bash
# النسخ واللصق
git clone <your-repo-url>
cd video-silence-remover
./deploy.sh deploy

# أو
docker-compose up --build
```

**استمتع بالخدمة!** 🎬✨
