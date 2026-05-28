import os
import sys
import customtkinter as ctk
from tkinter import filedialog, messagebox, ttk
try:
    from silence_remover import remove_silence
    SILENCE_REMOVER_AVAILABLE = True
except ImportError:
    SILENCE_REMOVER_AVAILABLE = False
    # Create a mock function for testing
    def remove_silence(input_file, output_file, threshold):
        import time
        time.sleep(1)  # Simulate processing
        return True
import threading

# ملاحظة: تم تعديل البرنامج بحيث يحفظ الفيديوهات المعالجة افتراضياً في سطح المكتب

class VideoSilenceRemoverApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Configure main window
        self.title("أداة إزالة السكتات من الفيديوهات")
        self.geometry("900x600")
        self.minsize(800, 500)
        
        # Set Arabic font
        self.after(100, lambda: self.set_font())
        
        # Create UI
        self.create_widgets()
        
        # Track progress
        self.progress = 0
        self.processing = False
        
    def set_font(self):
        # Set Arabic font
        self.option_add("*font", "Arial 12")
        
    def create_widgets(self):
        # Main container
        main_frame = ctk.CTkFrame(self)
        main_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        # Header frame for title and process button
        header_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        header_frame.pack(fill="x", pady=(10, 20), padx=10)
        
        # Title on the left
        title = ctk.CTkLabel(header_frame, 
                           text="أداة إزالة السكتات من الفيديوهات",
                           font=("Arial", 18, "bold"))
        title.pack(side="left")
        
        # Process button on the right
        self.process_btn = ctk.CTkButton(
            header_frame, 
            text="بدء المعالجة",
            command=self.start_processing,
            fg_color="#34a853",  # Modern green
            hover_color="#2e7d32"  # Darker green on hover
        )
        self.process_btn.pack(side="right", padx=(10, 0))
        
        # Input frame
        input_frame = ctk.CTkFrame(main_frame)
        input_frame.pack(pady=10, padx=10, fill="x")
        
        # Video file selection
        ctk.CTkLabel(input_frame, text="ملف الفيديو:").pack(anchor="w", pady=(10, 5))
        
        file_frame = ctk.CTkFrame(input_frame, fg_color="transparent")
        file_frame.pack(fill="x", pady=5)
        
        self.video_path = ctk.StringVar()
        self.entry_video = ctk.CTkEntry(file_frame, textvariable=self.video_path, width=400)
        self.entry_video.pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        browse_btn = ctk.CTkButton(file_frame, text="استعراض...", width=100,
                                 command=self.browse_video)
        browse_btn.pack(side="right")
        
        # Output file selection
        ctk.CTkLabel(input_frame, text="حفظ الملف الناتج كـ:").pack(anchor="w", pady=(10, 5))
        
        output_frame = ctk.CTkFrame(input_frame, fg_color="transparent")
        output_frame.pack(fill="x", pady=5)
        
        self.output_path = ctk.StringVar()
        self.entry_output = ctk.CTkEntry(output_frame, textvariable=self.output_path, width=400)
        self.entry_output.pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        output_btn = ctk.CTkButton(output_frame, text="استعراض...", width=100,
                                 command=self.browse_output)
        output_btn.pack(side="right")
        
        # Settings frame
        settings_frame = ctk.CTkFrame(main_frame)
        settings_frame.pack(pady=10, padx=10, fill="x")
        
        # Silence threshold
        ctk.CTkLabel(settings_frame, text="حساسية اكتشاف الصمت:").pack(anchor="w", pady=(10, 5))
        
        self.threshold = ctk.IntVar(value=-40)
        threshold_frame = ctk.CTkFrame(settings_frame, fg_color="transparent")
        threshold_frame.pack(fill="x", pady=5)
        
        ctk.CTkLabel(threshold_frame, text="عالية").pack(side="right")
        self.threshold_slider = ctk.CTkSlider(threshold_frame, from_=-60, to=-20, 
                                            variable=self.threshold, number_of_steps=4)
        self.threshold_slider.pack(side="right", fill="x", expand=True, padx=10)
        ctk.CTkLabel(threshold_frame, text="منخفضة").pack(side="right")
        
        # Progress frame
        self.progress_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        self.progress_frame.pack(fill="x", pady=(5, 5), padx=20)  # Reduced padding
        
        # Progress bar with enhanced animation
        self.progress_bar = ttk.Progressbar(
            self.progress_frame, 
            orient="horizontal",
            length=400,
            mode='indeterminate',
            style="Custom.Horizontal.TProgressbar"
        )
        self.progress_bar.pack(fill="x", pady=(15, 5))  # More top padding
        
        # Create enhanced style for the progress bar
        style = ttk.Style()
        style.theme_use('default')
        
        # Configure the main progress bar style
        style.configure("Custom.Horizontal.TProgressbar",
                       troughcolor='#f1f3f4',
                       background='#4285f4',
                       bordercolor='#f1f3f4',
                       lightcolor='#e8f0fe',
                       darkcolor='#1a73e8',
                       troughrelief='flat',
                       borderwidth=0,
                       relief='flat')
        
        # Add a custom layout for the progress bar with rounded edges
        style.layout(
            'Custom.Horizontal.TProgressbar',
            [('Custom.Horizontal.Progressbar.trough',
              {'children': [('Custom.Horizontal.Progressbar.pbar',
                            {'side': 'left', 'sticky': 'ns'})],
               'sticky': 'nsew'}),
             ('Custom.Horizontal.Progressbar.label', {'sticky': ''})])
        
        # Configure the progress bar colors for different states
        style.map('Custom.Horizontal.TProgressbar',
                 background=[('active', '#4285f4'),
                            ('!disabled', '#4285f4')])
        
        # Encouraging messages with white text
        self.encouraging_messages = [
         "الصبر حلو 🍯",
         "Work Smart and Hard ⚡️🧠",
       "ماخلصتش والله 😅📌",
         "اشرب ميه 💦",
         "اتنفس كويس 😮‍💨",
         "لسه فاضل شوية 💪",



        ]
        self.message_index = 0
        self.message_label = ctk.CTkLabel(
            self.progress_frame, 
            text="",
            font=("Arial", 22, "bold"),  # Larger font size
            text_color="white"  # White text color
        )
        self.message_label.pack(pady=(15, 5))
        
        # Status label
        self.status_label = ctk.CTkLabel(main_frame, text="")
        self.status_label.pack(pady=5)
        
        # Completion frame at the top (initially hidden)
        self.completion_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        # Don't pack it initially - it will be shown when processing completes
        
    def browse_video(self):
        filetypes = [
            ("ملفات الفيديو", "*.mp4 *.avi *.mkv *.mov"),
            ("كل الملفات", "*.*")
        ]
        filename = filedialog.askopenfilename(title="اختر ملف فيديو", filetypes=filetypes)
        if filename:
            self.video_path.set(filename)
            # Set default output filename on Desktop
            base, ext = os.path.splitext(os.path.basename(filename))

            # Get desktop path - handle both English and Arabic Windows
            desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
            if not os.path.exists(desktop_path):
                # Try alternative desktop names for different locales
                desktop_path = os.path.join(os.path.expanduser("~"), "سطح المكتب")

            # Ensure desktop directory exists
            os.makedirs(desktop_path, exist_ok=True)

            self.output_path.set(os.path.join(desktop_path, f"{base}_no_silence{ext}"))
    
    def browse_output(self):
        initial_file = self.output_path.get()
        if not initial_file:
            # Set default to desktop if no output path is set
            desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
            if not os.path.exists(desktop_path):
                desktop_path = os.path.join(os.path.expanduser("~"), "سطح المكتب")
            initial_file = os.path.join(desktop_path, "output.mp4")
        else:
            initial_file = os.path.basename(initial_file)

        filetypes = [
            ("ملفات الفيديو", "*.mp4"),
            ("كل الملفات", "*.*")
        ]
        filename = filedialog.asksaveasfilename(
            title="حفظ الملف الناتج",
            defaultextension=".mp4",
            filetypes=filetypes,
            initialfile=initial_file,
            initialdir=os.path.dirname(self.output_path.get()) if self.output_path.get() else None
        )
        if filename:
            self.output_path.set(filename)
    
    def update_progress(self, value=None):
        if value is not None:
            self.progress_bar['value'] = value
        self.update_encouraging_message()
        self.update_idletasks()
        
    def update_encouraging_message(self):
        # Update message every 5 seconds if processing
        if self.processing and hasattr(self, 'message_label'):
            self.message_index = (self.message_index + 1) % len(self.encouraging_messages)
            self.message_label.configure(text=self.encouraging_messages[self.message_index])
            self.after(5000, self.update_encouraging_message)
    
    def process_video(self):
        try:
            input_file = self.video_path.get()
            output_file = self.output_path.get()
            threshold = self.threshold.get()
            
            if not input_file or not output_file:
                messagebox.showerror("خطأ", "الرجاء تحديد ملف الإدخال وملف الإخراج")
                return
                
            self.status_label.configure(text="")
            self.update_progress(0)
            
            # Run the actual processing in a separate thread
            def run():
                try:
                    if not SILENCE_REMOVER_AVAILABLE:
                        # If silence_remover is not available, show error
                        self.after(0, lambda: messagebox.showerror("خطأ", "مكتبة معالجة الفيديو غير متوفرة. الرجاء تثبيت المكتبات المطلوبة."))
                        self.after(0, lambda: self.status_label.configure(text="خطأ: مكتبات غير متوفرة"))
                        self.after(0, self.processing_complete)
                        return
                    
                    # Update status to show processing has started
                    self.after(0, lambda: self.status_label.configure(text="جاري تحميل الفيديو..."))
                    
                    # Call the actual silence removal function
                    success = remove_silence(input_file, output_file, threshold)
                    
                    if success:
                        self.after(0, lambda: self.status_label.configure(text="تمت المعالجة بنجاح"))
                        self.after(0, self.processing_complete)
                    else:
                        self.after(0, lambda: messagebox.showwarning("تحذير", "لم يتم العثور على أجزاء غير صامتة في الفيديو، أو حدث خطأ في المعالجة"))
                        self.after(0, lambda: self.status_label.configure(text="لم تتم المعالجة - لم يتم العثور على أجزاء غير صامتة"))
                        self.after(0, self.processing_complete)
                except Exception as e:
                    self.after(0, lambda: messagebox.showerror("خطأ", f"حدث خطأ: {str(e)}"))
                    self.after(0, lambda: self.status_label.configure(text=f"خطأ: {str(e)}"))
                    self.after(0, self.processing_complete)
            
            thread = threading.Thread(target=run)
            thread.daemon = True
            thread.start()
            
        except Exception as e:
            messagebox.showerror("خطأ", f"حدث خطأ: {str(e)}")
            self.processing_complete()
    
    def start_processing(self):
        if not self.processing:
            # Remove any existing completion message from bottom
            if hasattr(self, 'completion_frame'):
                self.completion_frame.pack_forget()
                # Clear any existing widgets in completion frame
                for widget in self.completion_frame.winfo_children():
                    widget.destroy()

            # Reset progress bar color to blue for processing
            style = ttk.Style()
            style.configure("Custom.Horizontal.TProgressbar",
                           troughcolor='#f1f3f4',
                           background='#4285f4',  # Blue for processing
                           bordercolor='#f1f3f4',
                           lightcolor='#e8f0fe',
                           darkcolor='#1a73e8')

            self.processing = True
            self.process_btn.configure(
                text="إيقاف",
                fg_color="#ea4335",  # Modern red for stop
                hover_color="#d33b2c"  # Darker red on hover
            )
            # Start smoother animation with custom interval
            self.progress_bar.start(15)  # Slightly faster animation
            self.message_index = 0
            self.update_encouraging_message()
            self.process_video()
            
            # Schedule animation updates for smoother effect
            self.animate_progress()
        else:
            # Stop processing
            self.processing = False
            self.process_btn.configure(
                text="بدء المعالجة",
                fg_color="#1a73e8",  # Modern blue
                hover_color="#1557b0"  # Darker blue on hover
            )
            self.progress_bar.stop()
            self.status_label.configure(text="تم الإيقاف")
            if hasattr(self, 'message_label'):
                self.message_label.configure(text="تم إيقاف المعالجة")
    
    def animate_progress(self):
        if self.processing:
            # Smooth animation effect
            current_value = self.progress_bar['value']
            if current_value >= 100:
                self.progress_bar['value'] = 0
            else:
                self.progress_bar['value'] = current_value + 1
            self.after(50, self.animate_progress)
    
    def open_output_folder(self):
        """Open the output folder with the file selected"""
        import subprocess
        import os
        import time
        
        # Get the output file path and normalize it
        output_file = os.path.abspath(self.output_path.get())
        output_dir = os.path.dirname(output_file)
        
        # Make sure the file exists
        if not os.path.exists(output_file):
            messagebox.showerror("خطأ", "لم يتم العثور على الملف النهائي")
            return
            
        try:
            # First try using the full path with explorer /select
            subprocess.Popen(f'explorer /select,"{output_file}"')
            
            # If that fails (which it shouldn't), fall back to just opening the folder
            time.sleep(0.5)  # Small delay to ensure the first command has time to execute
            if not os.path.exists(output_file):
                os.startfile(output_dir)
                
        except Exception as e:
            # If all else fails, just open the folder
            os.startfile(output_dir)

    def play_completion_sound(self):
        """Play a completion sound notification"""
        try:
            # Try to use winsound for Windows system sound
            import winsound
            # Play a pleasant notification sound (SYSTEMASTERISK)
            winsound.MessageBeep(winsound.MB_ICONASTERISK)
        except (ImportError, AttributeError):
            try:
                # Alternative: use playsound if available
                from playsound import playsound
                # You can replace this with a custom sound file path if desired
                playsound('SystemAsterisk')  # Windows system sound
            except ImportError:
                # Final fallback: just print a notification (no sound)
                print("🎵 اكتملت المعالجة! (تعذر تشغيل الصوت)")
    
    def processing_complete(self):
        self.processing = False
        self.process_btn.configure(
            text="بدء المعالجة",
            fg_color="#1a73e8",  # Modern blue
            hover_color="#1557b0"  # Darker blue on hover
        )
        self.progress_bar.stop()
        self.progress_bar['value'] = 100

        # Change progress bar color to green for completion
        style = ttk.Style()
        style.configure("Custom.Horizontal.TProgressbar",
                       troughcolor='#f1f3f4',
                       background='#34a853',  # Green for completion
                       bordercolor='#f1f3f4',
                       lightcolor='#e8f0fe',
                       darkcolor='#2e7d32')

        # Play completion sound notification
        self.play_completion_sound()
        
        # Show completion frame at the bottom after status label
        self.completion_frame.pack(fill="x", pady=(10, 0), padx=10, after=self.status_label)
        
        # Clear any existing widgets in completion frame
        for widget in self.completion_frame.winfo_children():
            widget.destroy()
        
        # Success message
        ctk.CTkLabel(
            self.completion_frame,
            text="اكتملت المعالجة بنجاح! 🎉",
            font=("Arial", 14, "bold"),
            text_color="#34a853"
        ).pack(side="left", padx=(0, 20))

        # Open folder button - Enhanced design
        ctk.CTkButton(
            self.completion_frame,
            text="فتح مكان الملف النهائي",
            command=self.open_output_folder,
            height=45,  # Even larger button
            width=280,  # Wider button
            font=("Arial", 15, "bold"),  # Larger, bolder font
            fg_color=["#34a853", "#2e7d32"],  # Gradient green
            hover_color="#1b5e20",  # Darker green on hover
            corner_radius=15,  # More rounded corners
            border_width=3,
            border_color="#1b5e20",
            text_color="white",
            bg_color="transparent"
        ).pack(side="left", padx=(0, 10))

if __name__ == "__main__":
    app = VideoSilenceRemoverApp()
    app.mainloop()
