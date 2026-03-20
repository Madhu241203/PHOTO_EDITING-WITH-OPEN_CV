import streamlit as st
import cv2
import numpy as np
from PIL import Image
import io

st.title("📸  Photo Editor")

# Load image (local path)
image = Image.open(r"C:\Users\madhu\Downloads\mahesh-babu.jpg")
img = np.array(image)

img_display = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
st.image(img_display, caption="Original Image", width="stretch")

# Sidebar Controls
st.sidebar.header("🛠 Controls")

# Resize
st.sidebar.subheader("Resize")
width = st.sidebar.slider("Width", 100, 1000, img.shape[1])
height = st.sidebar.slider("Height", 100, 1000, img.shape[0])
resized = cv2.resize(img, (width, height))

# Brightness & Contrast
st.sidebar.subheader("Adjustments")
brightness = st.sidebar.slider("Brightness", -100, 100, 0)
contrast = st.sidebar.slider("Contrast", 1.0, 3.0, 1.0)
adjusted = cv2.convertScaleAbs(resized, alpha=contrast, beta=brightness)

# Filters
st.sidebar.subheader("Filters")
filter_option = st.sidebar.selectbox(
    "Choose Filter",
    ["None", "Grayscale", "Blur", "Sharpen", "Canny Edge", "Sketch", "Warm", "Cool"]
)

# Apply Filters
if filter_option == "Grayscale":
    adjusted = cv2.cvtColor(adjusted, cv2.COLOR_BGR2GRAY)

elif filter_option == "Blur":
    adjusted = cv2.GaussianBlur(adjusted, (15, 15), 0)

elif filter_option == "Sharpen":
    kernel = np.array([[0, -1, 0],
                       [-1, 5, -1],
                       [0, -1, 0]])
    adjusted = cv2.filter2D(adjusted, -1, kernel)

elif filter_option == "Canny Edge":
    gray = cv2.cvtColor(adjusted, cv2.COLOR_BGR2GRAY)
    adjusted = cv2.Canny(gray, 100, 200)

elif filter_option == "Sketch":
    gray = cv2.cvtColor(adjusted, cv2.COLOR_BGR2GRAY)
    inv = 255 - gray
    blur = cv2.GaussianBlur(inv, (21, 21), 0)
    adjusted = cv2.divide(gray, 255 - blur, scale=256)

elif filter_option == "Warm":
    # Increase red channel
    adjusted = adjusted.copy()
    adjusted[:, :, 2] = cv2.add(adjusted[:, :, 2], 30)

elif filter_option == "Cool":
    # Increase blue channel
    adjusted = adjusted.copy()
    adjusted[:, :, 0] = cv2.add(adjusted[:, :, 0], 30)

# Rotation
st.sidebar.subheader("Rotate")
angle = st.sidebar.slider("Angle", 0, 360, 0)

(h, w) = adjusted.shape[:2]
center = (w // 2, h // 2)
matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
adjusted = cv2.warpAffine(adjusted, matrix, (w, h))

# Flip
st.sidebar.subheader("Flip")
flip_option = st.sidebar.selectbox("Flip Type", ["None", "Horizontal", "Vertical"])

if flip_option == "Horizontal":
    adjusted = cv2.flip(adjusted, 1)
elif flip_option == "Vertical":
    adjusted = cv2.flip(adjusted, 0)

# Show Edited Image
if len(adjusted.shape) == 3:  # color image
    adjusted_display = cv2.cvtColor(adjusted, cv2.COLOR_BGR2RGB)
else:  # grayscale image
    adjusted_display = adjusted

st.image(adjusted_display, caption="Edited Image", width="stretch")

# Download Image
result = Image.fromarray(adjusted)
buf = io.BytesIO()
result.save(buf, format="PNG")

st.download_button(
    label=" Download Image",
    data=buf.getvalue(),
    file_name="edited_image.png",
    mime="image/png"
)