import streamlit as st
import requests
import os
import time
from pathlib import Path

# إعدادات الصفحة
st.set_page_config(
    page_title="Video Silence Remover",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# دعم اللغات المتعددة
def get_text(lang):
    texts = {
        'ar': {
            'title': 'إزالة الصمت من الفيديوهات',
            'subtitle': 'أداة ذكية لإزالة الأجزاء الصامتة من الفيديوهات',
            'upload_title': 'رفع فيديو للمعالجة',
            'upload_help': 'اختر ملف فيديو من جهازك (MP4, AVI, MOV, إلخ)',
            'process_button': 'معالجة الفيديو',
            'processing': 'جاري معالجة الفيديو...',
            'success_title': 'تمت المعالجة بنجاح!',
            'success_message': 'تم إزالة الصمت من الفيديو بنجاح',
            'download_button': 'تحميل الفيديو المعالج',
            'instructions_title': 'كيفية الاستخدام',
            'instructions': [
                '1. ارفع ملف فيديو من جهازك',
                '2. اضغط على زر "معالجة الفيديو"',
                '3. انتظر حتى اكتمال المعالجة',
                '4. حمل الفيديو المعالج من الزر أدناه'
            ],
            'api_error': 'خطأ في الاتصال بالـ API',
            'file_error': 'خطأ في معالجة الملف',
            'no_file': 'يرجى اختيار ملف فيديو أولاً'
        },
        'en': {
            'title': 'Video Silence Remover',
            'subtitle': 'Smart tool to remove silent parts from videos',
            'upload_title': 'Upload Video for Processing',
            'upload_help': 'Choose a video file from your device (MP4, AVI, MOV, etc.)',
            'process_button': 'Process Video',
            'processing': 'Processing video...',
            'success_title': 'Processing Successful!',
            'success_message': 'Silence has been successfully removed from the video',
            'download_button': 'Download Processed Video',
            'instructions_title': 'How to Use',
            'instructions': [
                '1. Upload a video file from your device',
                '2. Click "Process Video" button',
                '3. Wait for processing to complete',
                '4. Download the processed video using the button below'
            ],
            'api_error': 'Error connecting to API',
            'file_error': 'Error processing file',
            'no_file': 'Please select a video file first'
        }
    }
    return texts.get(lang, texts['en'])

# اختيار اللغة
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    language = st.selectbox("Language / اللغة", ["en", "ar"], index=0)

text = get_text(language)

# العنوان الرئيسي
st.markdown(f"""
# {text['title']}
### {text['subtitle']}
""")

# الشريط الجانبي مع التعليمات
with st.sidebar:
    st.markdown(f"## {text['instructions_title']}")
    for instruction in text['instructions']:
        st.markdown(f"• {instruction}")
    
    st.markdown("---")
    st.markdown("### API Status")
    try:
        response = requests.get("http://localhost:8000/", timeout=5)
        if response.status_code == 200:
            st.success("✅ API متاح / Available")
        else:
            st.error("❌ API غير متاح / Unavailable")
    except:
        st.error("❌ API غير متاح / Unavailable")
        st.info("تأكد من تشغيل الـ API أولاً / Make sure API is running")

# المحتوى الرئيسي
col1, col2 = st.columns([2, 1])

with col1:
    # رفع الملف
    st.markdown(f"## {text['upload_title']}")
    uploaded_file = st.file_uploader(
        text['upload_help'],
        type=['mp4', 'avi', 'mov', 'mkv', 'wmv', 'flv', 'webm'],
        help="اختر ملف فيديو للمعالجة"
    )
    
    # معالجة الفيديو
    if st.button(text['process_button'], type="primary", disabled=uploaded_file is None):
        if uploaded_file is not None:
            with st.spinner(text['processing']):
                try:
                    # إرسال الملف إلى الـ API
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
                    response = requests.post("http://localhost:8000/process-video/", files=files)
                    
                    if response.status_code == 200:
                        result = response.json()
                        st.success(f"✅ {text['success_title']}")
                        st.info(f"📁 {text['success_message']}")
                        
                        # حفظ معلومات النتيجة في الجلسة
                        st.session_state['processed_file'] = result['output_filename']
                        st.session_state['processed_path'] = result['output_path']
                        st.session_state['original_name'] = uploaded_file.name
                        
                        # إعادة تحميل الصفحة لإظهار زر التحميل
                        st.rerun()
                    else:
                        st.error(f"❌ {text['api_error']}: {response.status_code}")
                        if response.text:
                            st.error(f"تفاصيل الخطأ: {response.text}")
                            
                except requests.exceptions.ConnectionError:
                    st.error(f"❌ {text['api_error']}: لا يمكن الاتصال بالخادم")
                    st.info("تأكد من تشغيل الـ API على http://localhost:8000")
                except Exception as e:
                    st.error(f"❌ {text['file_error']}: {str(e)}")
        else:
            st.warning(f"⚠️ {text['no_file']}")

with col2:
    # معلومات إضافية
    st.markdown("### 📊 معلومات المعالجة")
    st.info("""
    **الميزات:**
    - إزالة تلقائية للصمت
    - جودة عالية للفيديو الناتج
    - دعم جميع صيغ الفيديو الشائعة
    - معالجة سريعة وذكية
    """)
    
    st.markdown("### 🔧 إعدادات متقدمة")
    st.info("""
    **إعدادات الـ API:**
    - عتبة الصمت: -40 dB
    - الحد الأدنى لمدة الصمت: 0.5 ثانية
    - جودة الفيديو: عالية (CRF 18)
    """)

# زر التحميل (يظهر بعد المعالجة الناجحة)
if 'processed_file' in st.session_state:
    st.markdown("---")
    st.markdown(f"## {text['success_title']}")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        # قراءة الملف المعالج
        try:
            processed_path = st.session_state['processed_path']
            if os.path.exists(processed_path):
                with open(processed_path, "rb") as file:
                    file_data = file.read()
                
                st.download_button(
                    label=f"📥 {text['download_button']}",
                    data=file_data,
                    file_name=st.session_state['processed_file'],
                    mime="video/mp4",
                    type="primary"
                )
                
                st.success(f"✅ الملف جاهز للتحميل: {st.session_state['processed_file']}")
            else:
                st.error("❌ الملف المعالج غير موجود")
        except Exception as e:
            st.error(f"❌ خطأ في قراءة الملف: {str(e)}")

# تذييل الصفحة
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>Video Silence Remover - إزالة الصمت من الفيديوهات</p>
    <p>Powered by FastAPI & Streamlit</p>
</div>
""", unsafe_allow_html=True)
