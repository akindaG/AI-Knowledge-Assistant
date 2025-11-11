import streamlit as st
from src.pdf_processing import extract_text_from_pdf
from src.image_processing import extract_text_from_image
from src.audio_processing import audio_to_text

st.title("AI Multi-Modal Knowledge Assistant")

uploaded_file = st.file_uploader("Upload a PDF, Image, or Audio", type=["pdf","png","jpg","mp3","wav"])
if uploaded_file:
    if uploaded_file.type == "application/pdf":
        text = extract_text_from_pdf(uploaded_file)
    elif uploaded_file.type.startswith("image/"):
        text = extract_text_from_image(uploaded_file)
    else:
        text = audio_to_text(uploaded_file)
    st.text_area("Extracted Text / Transcript", value=text, height=300)
