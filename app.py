# app.py
import streamlit as st
from inference.predict import generate_caption
from PIL import Image

st.title("Image Caption Generator 🚀")
st.write("Upload an image and the AI will generate a caption.")

# Upload image
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Open image
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption='Uploaded Image', use_column_width=True)
    
    # Save temporarily
    temp_path = f"temp_image.jpg"
    image.save(temp_path)
    
    # Generate caption
    caption = generate_caption(temp_path)
    
    st.success("Generated Caption:")
    st.write(f"🖋️ {caption}")