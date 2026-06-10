import streamlit as st
from rembg import remove
from PIL import Image
import io

st.set_page_config(page_title="AI Background Remover", layout="centered")

st.title("🧼 AI Background Remover")
st.write("Upload an image and remove background instantly using AI")

# Upload file
uploaded_file = st.file_uploader("Choose an image", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    # Open image
    input_image = Image.open(uploaded_file)

    st.subheader("📸 Original Image")
    st.image(input_image, use_container_width=True)

    if st.button("Remove Background 🚀"):
        with st.spinner("Processing..."):
            # Remove background
            output_image = remove(input_image)

            # Show result
            st.subheader("✨ Result (No Background)")
            st.image(output_image, use_container_width=True)

            # Convert to bytes for download
            buf = io.BytesIO()
            output_image.save(buf, format="PNG")
            byte_im = buf.getvalue()

            st.download_button(
                label="⬇️ Download PNG",
                data=byte_im,
                file_name="no_bg.png",
                mime="image/png"
            )