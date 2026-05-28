import os
import tempfile
from fastapi import FastAPI, File, UploadFile, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from silence_remover import remove_silence
import uvicorn

# إعدادات التطبيق
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB
ALLOWED_VIDEO_TYPES = [
    "video/mp4", "video/avi", "video/mov", "video/mkv", 
    "video/wmv", "video/flv", "video/webm", "video/quicktime"
]

app = FastAPI(
    title="Video Silence Remover API", 
    version="1.0.0",
    description="API لإزالة الصمت من الفيديوهات مع دعم الملفات حتى 50MB"
)

# إضافة CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# إنشاء مجلد temp إذا لم يكن موجوداً
TEMP_DIR = "temp"
if not os.path.exists(TEMP_DIR):
    os.makedirs(TEMP_DIR)
    print(f"تم إنشاء مجلد {TEMP_DIR}")

@app.get("/")
async def root():
    return {"message": "Welcome to Video Silence Remover API"}

@app.post("/process-video/")
async def process_video(file: UploadFile = File(...)):
    """
    معالجة فيديو لإزالة الصمت منه
    - الحد الأقصى لحجم الملف: 50MB
    - الصيغ المدعومة: MP4, AVI, MOV, MKV, WMV, FLV, WebM
    """
    try:
        # التحقق من نوع الملف
        if file.content_type not in ALLOWED_VIDEO_TYPES:
            raise HTTPException(
                status_code=400, 
                detail=f"نوع الملف غير مدعوم. الأنواع المدعومة: {', '.join(ALLOWED_VIDEO_TYPES)}"
            )
        
        # قراءة الملف للتحقق من الحجم
        content = await file.read()
        file_size = len(content)
        
        # التحقق من حجم الملف
        if file_size > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413, 
                detail=f"حجم الملف كبير جداً. الحد الأقصى المسموح: {MAX_FILE_SIZE // (1024*1024)}MB، حجم الملف الحالي: {file_size // (1024*1024)}MB"
            )
        
        # إنشاء مسار الملف المؤقت
        input_file_path = os.path.join(TEMP_DIR, file.filename)
        output_file_path = os.path.join(TEMP_DIR, f"processed_{file.filename}")
        
        # حفظ الملف المرفوع
        with open(input_file_path, "wb") as buffer:
            buffer.write(content)
        
        print(f"تم حفظ الملف: {input_file_path} (الحجم: {file_size // (1024*1024)}MB)")
        
        # معالجة الفيديو لإزالة الصمت
        success = remove_silence(input_file_path, output_file_path)
        
        if success:
            # حذف الملف الأصلي المؤقت
            os.remove(input_file_path)
            
            return JSONResponse(
                status_code=200,
                content={
                    "message": "تمت معالجة الفيديو بنجاح",
                    "output_filename": f"processed_{file.filename}",
                    "output_path": output_file_path,
                    "file_size_mb": file_size // (1024*1024),
                    "download_url": f"/download/processed_{file.filename}"
                }
            )
        else:
            # حذف الملفات المؤقتة في حالة الفشل
            if os.path.exists(input_file_path):
                os.remove(input_file_path)
            if os.path.exists(output_file_path):
                os.remove(output_file_path)
            
            raise HTTPException(status_code=500, detail="فشل في معالجة الفيديو")
            
    except HTTPException:
        # إعادة رفع HTTPException كما هي
        raise
    except Exception as e:
        # تنظيف الملفات المؤقتة في حالة حدوث خطأ
        if 'input_file_path' in locals() and os.path.exists(input_file_path):
            try:
                os.remove(input_file_path)
            except:
                pass
        if 'output_file_path' in locals() and os.path.exists(output_file_path):
            try:
                os.remove(output_file_path)
            except:
                pass
        
        raise HTTPException(status_code=500, detail=f"حدث خطأ أثناء معالجة الفيديو: {str(e)}")

@app.get("/download/{filename}")
async def download_file(filename: str):
    """تحميل الملف المعالج"""
    from fastapi.responses import FileResponse
    
    file_path = os.path.join(TEMP_DIR, filename)
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="الملف غير موجود")
    
    return FileResponse(
        path=file_path,
        filename=filename,
        media_type='video/mp4'
    )

@app.get("/health")
async def health_check():
    """فحص صحة الخدمة"""
    return {
        "status": "healthy",
        "message": "الخدمة تعمل بشكل طبيعي",
        "max_file_size_mb": MAX_FILE_SIZE // (1024*1024),
        "supported_formats": ALLOWED_VIDEO_TYPES
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
