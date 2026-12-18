import streamlit as st
from PIL import Image
import easyocr
from deep_translator import GoogleTranslator
import numpy as np

# Set up the Streamlit page layout
st.set_page_config(page_title="Image Text Translator", layout="wide")
st.title("📸 Image Text Extractor & Translator")
st.write("Upload an image, extract its text, and translate it into any language instantly!")

# Initialize the EasyOCR Reader (caches it so it doesn't reload every time)
@st.cache_resource
def load_ocr():
    return easyocr.Reader(['en']) # Add more language codes if needed, e.g., ['en', 'es']

reader = load_ocr()

# Sidebar for language selection
st.sidebar.header("Translation Settings")
# Get a dictionary of supported languages
langs_dict = GoogleTranslator().get_supported_languages(as_dict=True)
target_lang = st.sidebar.selectbox("Select Target Language", list(langs_dict.keys()), index=list(langs_dict.keys()).index("spanish"))

# File uploader widget
uploaded_file = st.file_uploader("Choose an image...",  type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Open and display the image
    image = Image.open(uploaded_file)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🖼️ Uploaded Image")
        st.image(image, use_container_width=True)

    # Process the image
    with st.spinner("Extracting text from image..."):
        # Convert PIL Image to numpy array for EasyOCR
        image_np = np.array(image)
        # Extract text
        ocr_result = reader.readtext(image_np, detail=0)
        extracted_text = " ".join(ocr_result)

    if extracted_text.strip():
        with col2:
            st.subheader("📝 Extracted Text")
            st.info(extracted_text)
            
            # Translate the text
            with st.spinner(f"Translating to {target_lang.title()}..."):
                try:
                    translated_text = GoogleTranslator(source='auto', target=langs_dict[target_lang]).translate(extracted_text)
                    
                    st.subheader("🔮 Translated Text")
                    st.success(translated_text)
                except Exception as e:
                    st.error(f"Translation Error: {e}")
    else:
        with col2:
            st.warning("⚠️ No text detected in the image. Try a clearer image with readable text.")