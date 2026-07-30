import streamlit as st
from PIL import Image
import easyocr
import numpy as np

st.set_page_config(page_title="Receipt Scanner", page_icon="📸")

st.title("📸 AI Receipt Scanner")

uploaded_file = st.file_uploader(
    "Upload Receipt",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file:

    image = Image.open(uploaded_file)

    st.image(image, caption="Uploaded Receipt", use_container_width=True)

    if st.button("🔍 Extract Text"):

        with st.spinner("Reading receipt..."):

            reader = easyocr.Reader(['en'])

            img = np.array(image)

            results = reader.readtext(img)

        st.success("OCR Completed ✅")

        extracted_text = ""

        for result in results:
            extracted_text += result[1] + "\n"

        st.subheader("Extracted Text")

        st.text_area(
            "",
            extracted_text,
            height=250
        )