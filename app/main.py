import os
import shutil
from fastapi import FastAPI, File, UploadFile, HTTPException, Request
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import uvicorn
from silence_remover import remove_silence

# إنشاء تطبيق FastAPI
app = FastAPI(
    title="Video Silence Remover",
    description="أداة لإزالة الصمت من الفيديوهات",
    version="1.0.0"
)

# إعداد القوالب
templates = Jinja2Templates(directory="templates")

# إنشاء مجلد temp إذا لم يكن موجوداً
TEMP_DIR = "temp"
if not os.path.exists(TEMP_DIR):
    os.makedirs(TEMP_DIR)
    print(f"تم إنشاء مجلد {TEMP_DIR}")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """الصفحة الرئيسية"""
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/remove-silence")
async def remove_silence_endpoint(file: UploadFile = File(...)):
    """
    معالجة فيديو لإزالة الصمت منه باستخدام silence_remover.py
    """
    try:
        # التحقق من نوع الملف
        if not file.content_type.startswith('video/'):
            raise HTTPException(status_code=400, detail="الملف يجب أن يكون فيديو")
        
        # إنشاء مسار الملف المؤقت
        input_file_path = os.path.join(TEMP_DIR, file.filename)
        output_file_path = os.path.join(TEMP_DIR, f"processed_{file.filename}")
        
        # حفظ الملف المرفوع
        with open(input_file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        print(f"تم حفظ الملف: {input_file_path}")
        
        # استخدام دالة remove_silence الحقيقية
        print("جاري استخراج الصوت...")
        print("جاري كشف الأجزاء الصامتة...")
        
        success = remove_silence(input_file_path, output_file_path)
        
        if success:
            # حذف الملف الأصلي المؤقت
            os.remove(input_file_path)
            
            return {
                "message": "تمت معالجة الفيديو بنجاح - تم إزالة الصمت",
                "output_filename": f"processed_{file.filename}",
                "output_path": output_file_path,
                "download_url": f"/download/processed_{file.filename}"
            }
        else:
            # في حالة فشل المعالجة، نسخ الملف كما هو
            print("لم يتم العثور على أجزاء صامتة، نسخ الفيديو كما هو")
            shutil.copy2(input_file_path, output_file_path)
            os.remove(input_file_path)
            
            return {
                "message": "لم يتم العثور على أجزاء صامتة - تم نسخ الفيديو كما هو",
                "output_filename": f"processed_{file.filename}",
                "output_path": output_file_path,
                "download_url": f"/download/processed_{file.filename}"
            }
        
    except Exception as e:
        # تنظيف الملفات المؤقتة في حالة حدوث خطأ
        if 'input_file_path' in locals() and os.path.exists(input_file_path):
            os.remove(input_file_path)
        if 'output_file_path' in locals() and os.path.exists(output_file_path):
            os.remove(output_file_path)
        
        raise HTTPException(status_code=500, detail=f"حدث خطأ أثناء معالجة الفيديو: {str(e)}")

@app.get("/download/{filename}")
async def download_file(filename: str):
    """تحميل الملف المعالج"""
    file_path = os.path.join(TEMP_DIR, filename)
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="الملف غير موجود")
    
    return FileResponse(
        path=file_path,
        filename=filename,
        media_type='video/mp4'
    )

@app.get("/api/status")
async def api_status():
    """حالة الـ API"""
    return {"status": "running", "message": "API يعمل بشكل طبيعي"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
