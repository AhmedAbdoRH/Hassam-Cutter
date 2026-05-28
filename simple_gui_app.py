#!/usr/bin/env python3
"""
Video Silence Remover - تطبيق سطح المكتب المبسط
واجهة مستخدم بسيطة لإزالة الصمت من الفيديوهات
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import os
import sys
from pathlib import Path
import time
from silence_remover import remove_silence

class VideoSilenceRemoverApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🎬 Video Silence Remover - إزالة الصمت من الفيديوهات")
        self.root.geometry("700x600")
        self.root.resizable(True, True)
        
        # إعدادات التطبيق
        self.root.configure(bg='#2b2b2b')
        
        # متغيرات التطبيق
        self.input_file_path = None
        self.output_file_path = None
        self.processing = False
        
        # إنشاء مجلد temp إذا لم يكن موجوداً
        self.temp_dir = Path("temp")
        self.using_temp_dir = True
        try:
            self.temp_dir.mkdir(exist_ok=True)
        except PermissionError:
            # إذا فشل إنشاء مجلد temp، استخدم مجلد المستخدم
            import tempfile
            self.temp_dir = Path(tempfile.gettempdir()) / "video_silence_remover"
            self.temp_dir.mkdir(exist_ok=True)
            self.using_temp_dir = False
        
        self.setup_ui()
        
        # عرض رسالة إعلامية حول موقع الملفات
        if not self.using_temp_dir:
            messagebox.showinfo(
                "معلومات", 
                f"سيتم حفظ الملفات المعالجة في:\n{self.temp_dir}\n\nبدلاً من مجلد temp بسبب مشاكل الصلاحيات."
            )
        
    def setup_ui(self):
        """إعداد واجهة المستخدم"""
        
        # العنوان الرئيسي
        title_frame = tk.Frame(self.root, bg='#2b2b2b')
        title_frame.pack(pady=20)
        
        title_label = tk.Label(
            title_frame,
            text="🎬 Video Silence Remover",
            font=('Arial', 24, 'bold'),
            fg='#4CAF50',
            bg='#2b2b2b'
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="إزالة الصمت من الفيديوهات بذكاء",
            font=('Arial', 14),
            fg='#ffffff',
            bg='#2b2b2b'
        )
        subtitle_label.pack(pady=(5, 0))
        
        # إطار الملفات
        file_frame = tk.LabelFrame(
            self.root,
            text="📁 اختيار الفيديو",
            font=('Arial', 12, 'bold'),
            fg='#ffffff',
            bg='#2b2b2b',
            relief='ridge',
            bd=2
        )
        file_frame.pack(fill="x", padx=20, pady=10)
        
        # زر اختيار الملف
        self.select_button = tk.Button(
            file_frame,
            text="اختر ملف فيديو",
            command=self.select_file,
            font=('Arial', 12, 'bold'),
            bg='#4CAF50',
            fg='white',
            relief='raised',
            bd=2,
            padx=20,
            pady=10
        )
        self.select_button.pack(pady=15)
        
        # عرض اسم الملف المختار
        self.file_label = tk.Label(
            file_frame,
            text="لم يتم اختيار ملف",
            font=('Arial', 11),
            fg='#cccccc',
            bg='#2b2b2b',
            wraplength=600
        )
        self.file_label.pack(pady=(0, 15))
        
        # إطار الإعدادات
        settings_frame = tk.LabelFrame(
            self.root,
            text="⚙️ إعدادات المعالجة",
            font=('Arial', 12, 'bold'),
            fg='#ffffff',
            bg='#2b2b2b',
            relief='ridge',
            bd=2
        )
        settings_frame.pack(fill="x", padx=20, pady=10)
        
        # إعدادات معالجة الصوت
        threshold_frame = tk.Frame(settings_frame, bg='#2b2b2b')
        threshold_frame.pack(pady=15)
        
        tk.Label(
            threshold_frame,
            text="عتبة الصمت:",
            font=('Arial', 11),
            fg='#ffffff',
            bg='#2b2b2b'
        ).pack(side='left')
        
        self.silence_threshold = tk.Scale(
            threshold_frame,
            from_=-60,
            to=-10,
            orient='horizontal',
            bg='#2b2b2b',
            fg='#ffffff',
            highlightbackground='#2b2b2b',
            troughcolor='#404040',
            activebackground='#4CAF50',
            length=300
        )
        self.silence_threshold.set(-40)
        self.silence_threshold.pack(side='left', padx=10)
        
        self.threshold_label = tk.Label(
            threshold_frame,
            text="-40 dB",
            font=('Arial', 11, 'bold'),
            fg='#4CAF50',
            bg='#2b2b2b'
        )
        self.threshold_label.pack(side='left')
        
        # تحديث التسمية عند تغيير القيمة
        self.silence_threshold.configure(command=self.update_threshold_label)
        
        # خيار H.265 HEVC
        self.use_hevc = tk.BooleanVar()
        self.hevc_checkbox = tk.Checkbutton(
            settings_frame,
            text="استخدام H.265 HEVC (جودة أعلى، حجم أصغر)",
            variable=self.use_hevc,
            font=('Arial', 11),
            fg='#ffffff',
            bg='#2b2b2b',
            selectcolor='#2b2b2b',
            activebackground='#2b2b2b',
            activeforeground='#ffffff'
        )
        self.hevc_checkbox.pack(pady=(10, 0))
        
        # إطار المعالجة
        process_frame = tk.LabelFrame(
            self.root,
            text="🚀 معالجة الفيديو",
            font=('Arial', 12, 'bold'),
            fg='#ffffff',
            bg='#2b2b2b',
            relief='ridge',
            bd=2
        )
        process_frame.pack(fill="x", padx=20, pady=10)
        
        # زر المعالجة
        self.process_button = tk.Button(
            process_frame,
            text="ابدأ المعالجة",
            command=self.start_processing,
            font=('Arial', 14, 'bold'),
            bg='#2196F3',
            fg='white',
            relief='raised',
            bd=2,
            padx=30,
            pady=15,
            state='disabled'
        )
        self.process_button.pack(pady=15)
        
        # شريط التقدم
        self.progress_bar = ttk.Progressbar(
            process_frame,
            mode='determinate',
            length=400
        )
        self.progress_bar.pack(pady=10)
        
        # تسمية التقدم
        self.progress_label = tk.Label(
            process_frame,
            text="جاهز للمعالجة",
            font=('Arial', 11),
            fg='#ffffff',
            bg='#2b2b2b'
        )
        self.progress_label.pack(pady=(0, 15))
        
        # إطار النتائج
        result_frame = tk.LabelFrame(
            self.root,
            text="📊 النتائج",
            font=('Arial', 12, 'bold'),
            fg='#ffffff',
            bg='#2b2b2b',
            relief='ridge',
            bd=2
        )
        result_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        # منطقة النتائج
        self.result_text = tk.Text(
            result_frame,
            height=8,
            font=('Consolas', 10),
            bg='#1e1e1e',
            fg='#ffffff',
            insertbackground='white',
            selectbackground='#4CAF50',
            wrap='word'
        )
        self.result_text.pack(fill="both", expand=True, padx=10, pady=10)
        
        # شريط تمرير
        scrollbar = ttk.Scrollbar(result_frame, orient="vertical", command=self.result_text.yview)
        scrollbar.pack(side="right", fill="y")
        self.result_text.configure(yscrollcommand=scrollbar.set)
        
        # أزرار النتائج
        button_frame = tk.Frame(result_frame, bg='#2b2b2b')
        button_frame.pack(pady=(0, 15))
        
        # زر فتح مجلد النتائج
        self.open_folder_button = tk.Button(
            button_frame,
            text="📁 فتح مجلد النتائج",
            command=self.open_output_folder,
            font=('Arial', 11),
            bg='#FF9800',
            fg='white',
            relief='raised',
            bd=2,
            state='disabled',
            padx=15
        )
        self.open_folder_button.pack(side='left', padx=(0, 10))
        
        # زر فتح الملف النهائي
        self.open_file_button = tk.Button(
            button_frame,
            text="🎬 فتح الملف النهائي",
            command=self.open_output_file,
            font=('Arial', 11),
            bg='#9C27B0',
            fg='white',
            relief='raised',
            bd=2,
            state='disabled',
            padx=15
        )
        self.open_file_button.pack(side='left')
        
    def update_threshold_label(self, value):
        """تحديث تسمية عتبة الصمت"""
        self.threshold_label.configure(text=f"{int(float(value))} dB")
        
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
                fg='#4CAF50'
            )
            self.process_button.configure(state='normal')
            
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
        self.process_button.configure(state='disabled')
        self.select_button.configure(state='disabled')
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
            success = remove_silence(str(self.input_file_path), str(self.output_file_path), threshold, self.use_hevc.get())
            
            if success:
                self.update_progress(100, "تمت المعالجة بنجاح! ✅")
                self.log_message("✅ تمت معالجة الفيديو بنجاح!")
                self.log_message(f"الملف الناتج: {self.output_file_path.name}")
                self.log_message(f"مسار الملف: {self.output_file_path}")
                if self.use_hevc.get():
                    self.log_message("🎬 جودة: HIGH (H.265 HEVC)")
                else:
                    self.log_message("🎬 جودة: HIGH (H.264)")
                
                # حساب حجم الملف
                if self.output_file_path.exists():
                    file_size = self.output_file_path.stat().st_size / (1024 * 1024)
                    self.log_message(f"حجم الملف الناتج: {file_size:.2f} MB")
                
                # تفعيل أزرار النتائج
                self.open_folder_button.configure(state='normal')
                self.open_file_button.configure(state='normal')
                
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
            self.process_button.configure(state='normal')
            self.select_button.configure(state='normal')
            
    def update_progress(self, value, text):
        """تحديث شريط التقدم والنص"""
        self.progress_bar['value'] = value
        self.progress_label.configure(text=text)
        self.root.update()
        
    def open_output_folder(self):
        """فتح مجلد النتائج"""
        if self.output_file_path and self.output_file_path.exists():
            os.startfile(str(self.output_file_path.parent))
        else:
            messagebox.showwarning("تحذير", "لا يوجد ملف ناتج")
            
    def open_output_file(self):
        """فتح الملف النهائي"""
        if self.output_file_path and self.output_file_path.exists():
            os.startfile(str(self.output_file_path))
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
