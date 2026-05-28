# استخدام Python 3.11 slim كصورة أساسية
FROM python:3.11-slim

# تعيين متغيرات البيئة
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV DEBIAN_FRONTEND=noninteractive

# تحديث النظام وتثبيت ffmpeg والمكتبات المطلوبة
RUN apt-get update && apt-get install -y \
    ffmpeg \
    libsndfile1 \
    libsndfile1-dev \
    libasound2-dev \
    portaudio19-dev \
    libportaudio2 \
    libportaudiocpp0 \
    libsndfile1 \
    libflac-dev \
    libvorbis-dev \
    libogg-dev \
    libopus-dev \
    libmp3lame-dev \
    libmad0-dev \
    libavcodec-dev \
    libavformat-dev \
    libavutil-dev \
    libswscale-dev \
    libswresample-dev \
    && rm -rf /var/lib/apt/lists/*

# إنشاء مجلد العمل
WORKDIR /app

# نسخ ملفات المتطلبات
COPY requirements.txt .

# تثبيت المكتبات Python
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# نسخ ملفات التطبيق
COPY app/ ./app/
COPY templates/ ./templates/
COPY silence_remover.py .

# إنشاء مجلد للملفات المؤقتة
RUN mkdir -p temp

# إنشاء ملف تشغيل متعدد الخدمات
RUN echo '#!/bin/bash\n\
# تشغيل FastAPI في الخلفية\n\
uvicorn app.main:app --host 0.0.0.0 --port 8000 &\n\
\n\
# انتظار قليل لبدء FastAPI\n\
sleep 5\n\
\n\
# تشغيل Streamlit (إذا كان موجوداً)\n\
if [ -f "ui.py" ]; then\n\
    streamlit run ui.py --server.port=8501 --server.address=0.0.0.0 --server.headless=true\n\
else\n\
    # إذا لم يكن Streamlit موجوداً، استمر في تشغيل FastAPI فقط\n\
    wait\n\
fi\n\
' > start_services.sh && chmod +x start_services.sh

# فتح المنافذ
EXPOSE 8000 8501

# تعيين الصحة
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# تشغيل الخدمات
CMD ["./start_services.sh"]
