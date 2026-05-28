#!/usr/bin/env python3
"""
Video Silence Remover - تطبيق سطح المكتب
واجهة مستخدم جميلة لإزالة الصمت من الفيديوهات
"""

import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog, messagebox
import threading
import os
import sys
from pathlib import Path
import shutil
from silence_remover import remove_silence
import time

# إعدادات التطبيق
ctk.set_appearance_mode("dark")  # وضع داكن
ctk.set_default_color_theme("blue")  # ثيم أزرق

class VideoSilenceRemoverApp:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Video Silence Remover - إزالة الصمت من الفيديوهات")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # متغيرات التطبيق
        self.input_file_path = None
        self.output_file_path = None
        self.processing = False
        
        # إنشاء مجلد temp إذا لم يكن موجوداً
        self.temp_dir = Path("temp")
        self.temp_dir.mkdir(exist_ok=True)
        
        self.setup_ui()
        
    def setup_ui(self):
        """إعداد واجهة المستخدم"""
        
        # العنوان الرئيسي
        title_label = ctk.CTkLabel(
            self.root, 
            text="🎬 Video Silence Remover", 
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title_label.pack(pady=(20, 10))
        
        subtitle_label = ctk.CTkLabel(
            self.root, 
            text="إزالة الصمت من الفيديوهات بذكاء", 
            font=ctk.CTkFont(size=16)
        )
        subtitle_label.pack(pady=(0, 30))
        
        # إطار الملفات
        file_frame = ctk.CTkFrame(self.root)
        file_frame.pack(fill="x", padx=20, pady=10)
        
        # عنوان قسم الملفات
        file_title = ctk.CTkLabel(
            file_frame, 
            text="📁 اختيار الفيديو", 
            font=ctk.CTkFont(size=18, weight="bold")
        )
        file_title.pack(pady=(15, 10))
        
        # زر اختيار الملف
        self.select_button = ctk.CTkButton(
            file_frame,
            text="اختر ملف فيديو",
            command=self.select_file,
            font=ctk.CTkFont(size=14),
            height=40,
            width=200
        )
        self.select_button.pack(pady=10)
        
        # عرض اسم الملف المختار
        self.file_label = ctk.CTkLabel(
            file_frame,
            text="لم يتم اختيار ملف",
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        self.file_label.pack(pady=(0, 15))
        
        # إطار الإعدادات
        settings_frame = ctk.CTkFrame(self.root)
        settings_frame.pack(fill="x", padx=20, pady=10)
        
        settings_title = ctk.CTkLabel(
            settings_frame,
            text="⚙️ إعدادات المعالجة",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        settings_title.pack(pady=(15, 10))
        
        # إعدادات معالجة الصوت
        self.silence_threshold = ctk.CTkSlider(
            settings_frame,
            from_=-60,
            to=-10,
            number_of_steps=50,
            command=self.update_threshold_label
        )
        self.silence_threshold.set(-40)
        self.silence_threshold.pack(pady=10)
        
        self.threshold_label = ctk.CTkLabel(
            settings_frame,
            text="عتبة الصمت: -40 dB",
            font=ctk.CTkFont(size=12)
        )
        self.threshold_label.pack()
        
        # إطار المعالجة
        process_frame = ctk.CTkFrame(self.root)
        process_frame.pack(fill="x", padx=20, pady=10)
        
        process_title = ctk.CTkLabel(
            process_frame,
            text="🚀 معالجة الفيديو",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        process_title.pack(pady=(15, 10))
        
        # زر المعالجة
        self.process_button = ctk.CTkButton(
            process_frame,
            text="ابدأ المعالجة",
            command=self.start_processing,
            font=ctk.CTkFont(size=16, weight="bold"),
            height=50,
            width=250,
            state="disabled"
        )
        self.process_button.pack(pady=10)
        
        # شريط التقدم
        self.progress_bar = ctk.CTkProgressBar(process_frame)
        self.progress_bar.pack(fill="x", padx=20, pady=10)
        self.progress_bar.set(0)
        
        # تسمية التقدم
        self.progress_label = ctk.CTkLabel(
            process_frame,
            text="جاهز للمعالجة",
            font=ctk.CTkFont(size=12)
        )
        self.progress_label.pack(pady=(0, 10))
        
        # إطار النتائج
        result_frame = ctk.CTkFrame(self.root)
        result_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        result_title = ctk.CTkLabel(
            result_frame,
            text="📊 النتائج",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        result_title.pack(pady=(15, 10))
        
        # منطقة النتائج
        self.result_text = ctk.CTkTextbox(
            result_frame,
            height=150,
            font=ctk.CTkFont(size=12)
        )
        self.result_text.pack(fill="both", expand=True, padx=15, pady=(0, 15))
        
        # زر فتح مجلد النتائج
        self.open_folder_button = ctk.CTkButton(
            result_frame,
            text="فتح مجلد النتائج",
            command=self.open_output_folder,
            font=ctk.CTkFont(size=12),
            state="disabled"
        )
        self.open_folder_button.pack(pady=(0, 15))
        
    def update_threshold_label(self, value):
        """تحديث تسمية عتبة الصمت"""
        self.threshold_label.configure(text=f"عتبة الصمت: {int(value)} dB")
        
    def select_file(self):
        """اختيار ملف الفيديو"""
        file_types = [
            ("ملفات الفيديو", "*.mp4 *.avi *.mov *.mkv *.wmv *.flv *.webm"),
            ("MP4", "*.mp4"),
            ("AVI", "*.avi"),
            ("MOV", "*.mov"),
            ("MKV", "*.mkv"),
            ("جميع الملفات", "*.*")
        ]
        
        file_path = filedialog.askopenfilename(
            title="اختر ملف فيديو",
            filetypes=file_types
        )
        
        if file_path:
            self.input_file_path = file_path
            filename = os.path.basename(file_path)
            self.file_label.configure(
                text=f"✅ {filename}",
                text_color="green"
            )
            self.process_button.configure(state="normal")
            
            # عرض معلومات الملف
            file_size = os.path.getsize(file_path) / (1024 * 1024)  # MB
            self.log_message(f"تم اختيار الملف: {filename}")
            self.log_message(f"حجم الملف: {file_size:.2f} MB")
            
    def log_message(self, message):
        """إضافة رسالة إلى منطقة النتائج"""
        timestamp = time.strftime("%H:%M:%S")
        self.result_text.insert("end", f"[{timestamp}] {message}\n")
        self.result_text.see("end")
        self.root.update()
        
    def start_processing(self):
        """بدء معالجة الفيديو"""
        if not self.input_file_path or self.processing:
            return
            
        # إنشاء اسم الملف الناتج
        input_path = Path(self.input_file_path)
        self.output_file_path = self.temp_dir / f"processed_{input_path.name}"
        
        # تعطيل الأزرار
        self.process_button.configure(state="disabled")
        self.select_button.configure(state="disabled")
        self.processing = True
        
        # بدء المعالجة في thread منفصل
        self.processing_thread = threading.Thread(target=self.process_video)
        self.processing_thread.daemon = True
        self.processing_thread.start()
        
    def process_video(self):
        """معالجة الفيديو في thread منفصل"""
        try:
            self.log_message("🚀 بدء معالجة الفيديو...")
            self.update_progress(10, "جاري تحميل الفيديو...")
            
            # تحميل الفيديو
            time.sleep(0.5)
            self.update_progress(20, "جاري استخراج الصوت...")
            
            # استخراج الصوت
            time.sleep(0.5)
            self.update_progress(40, "جاري كشف الأجزاء الصامتة...")
            
            # كشف الأجزاء الصامتة
            time.sleep(0.5)
            self.update_progress(60, "جاري إزالة الصمت...")
            
            # الحصول على عتبة الصمت من الشريط
            threshold = int(self.silence_threshold.get())
            
            # إزالة الصمت
            success = remove_silence(str(self.input_file_path), str(self.output_file_path), threshold)
            
            if success:
                self.update_progress(100, "تمت المعالجة بنجاح! ✅")
                self.log_message("✅ تمت معالجة الفيديو بنجاح!")
                self.log_message(f"الملف الناتج: {self.output_file_path.name}")
                
                # حساب حجم الملف
                if self.output_file_path.exists():
                    file_size = self.output_file_path.stat().st_size / (1024 * 1024)
                    self.log_message(f"حجم الملف الناتج: {file_size:.2f} MB")
                
                # تفعيل زر فتح المجلد
                self.open_folder_button.configure(state="normal")
                
                # عرض رسالة نجاح
                messagebox.showinfo("نجح!", "تمت معالجة الفيديو بنجاح!")
                
            else:
                self.update_progress(0, "فشل في المعالجة ❌")
                self.log_message("❌ فشل في معالجة الفيديو")
                messagebox.showerror("خطأ", "فشل في معالجة الفيديو")
                
        except Exception as e:
            self.update_progress(0, "حدث خطأ ❌")
            self.log_message(f"❌ خطأ: {str(e)}")
            messagebox.showerror("خطأ", f"حدث خطأ أثناء المعالجة: {str(e)}")
            
        finally:
            # إعادة تفعيل الأزرار
            self.processing = False
            self.process_button.configure(state="normal")
            self.select_button.configure(state="normal")
            
    def update_progress(self, value, text):
        """تحديث شريط التقدم والنص"""
        self.progress_bar.set(value / 100)
        self.progress_label.configure(text=text)
        self.root.update()
        
    def open_output_folder(self):
        """فتح مجلد النتائج"""
        if self.output_file_path and self.output_file_path.exists():
            os.startfile(str(self.output_file_path.parent))
        else:
            messagebox.showwarning("تحذير", "لا يوجد ملف ناتج")
            
    def run(self):
        """تشغيل التطبيق"""
        self.root.mainloop()

def main():
    """الدالة الرئيسية"""
    try:
        app = VideoSilenceRemoverApp()
        app.run()
    except Exception as e:
        print(f"خطأ في تشغيل التطبيق: {e}")
        messagebox.showerror("خطأ", f"خطأ في تشغيل التطبيق: {e}")

if __name__ == "__main__":
    main()
