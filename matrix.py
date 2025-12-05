import streamlit as st
from PIL import Image
from matrix_transform import transform_image

st.title("Matrix Transformation App")

uploaded = st.file_uploader("Upload Image", type=["jpg","png","jpeg"])
if uploaded:
    img = Image.open(uploaded)

    # Slider controls
    tx = st.slider("Translate X", -300, 300, 0)
    ty = st.slider("Translate Y", -300, 300, 0)
    sx = st.slider("Scale X", 0.1, 3.0, 1.0)
    sy = st.slider("Scale Y", 0.1, 3.0, 1.0)
    angle = st.slider("Rotation", -180, 180, 0)
    shx = st.slider("Shear X", -1.0, 1.0, 0.0)
    shy = st.slider("Shear Y", -1.0, 1.0, 0.0)
    axis = st.selectbox("Reflection Axis", ["none", "x","y","y=x","origin"])

    # Apply transformation
    result = transform_image(img, tx, ty, sx, sy, angle, shx, shy, axis if axis!="none" else None)
    
    st.image(img, caption="Original Image", width=300)
    st.image(result, caption="Transformed Image", width=300)
