import streamlit as st
from PIL import Image
from pixel_art import pixelate, parse_hex_color
import os
import pathlib

st.set_page_config(page_title="Pixel Art Generator", layout="centered")
st.title("✨ Pixel Art Generator")
st.write("Upload your image and adjust the parameters to turn it into pixel art!")

st.sidebar.header("Settings")

uploaded_file = st.sidebar.file_uploader("Upload an image", type=["png", "jpg", "jpeg", "webp"])

if uploaded_file is not None:
    original_image = Image.open(uploaded_file)
    st.image(original_image, caption="Original Image", use_column_width=True)
    
    blocks = st.sidebar.slider("Pixel Width (Blocks)", 10, 200, 64, step=1)
    palette = st.sidebar.slider("Number of Colors", 2, 256, 16, step=1)
    scale = st.sidebar.slider("Scaling Factor", 1, 32, 16, step=1)
    
    dither = st.sidebar.checkbox("Dithering", value=False)
    blur = st.sidebar.slider("Edge Smoothing (Blur)", 0.0, 5.0, 0.0, step=0.1)
    
    method = st.sidebar.radio("Color Management Method", ["mediancut", "fastoctree"])
    
    add_grid = st.sidebar.checkbox("Add Grid", value=False)
    if add_grid:
        grid_color_str = st.sidebar.color_picker("Grid Color", value="#222222")
        grid_color = parse_hex_color(grid_color_str)
        grid_alpha = st.sidebar.slider("Grid Opacity", 0, 255, 128, step=1)
    else:
        grid_color = (0, 0, 0)
        grid_alpha = 0

    st.sidebar.markdown("---")

    st.subheader("Pixel Art")
    try:
        pixel_image = pixelate(
            img=original_image,
            blocks=blocks,
            palette=palette,
            scale=scale,
            dither=dither,
            blur=blur,
            method=method,
            add_grid=add_grid,
            grid_color=grid_color,
            grid_alpha=grid_alpha
        )
        
        st.image(pixel_image, caption="Generated Pixel Art", use_column_width=True)
        
        output_folder = pathlib.Path("output")
        if not output_folder.exists():
            output_folder.mkdir(parents=True)
        
        output_path = output_folder / f"{pathlib.Path(uploaded_file.name).stem}_pxart.png"
        pixel_image.save(output_path)
        
        with open(output_path, "rb") as file:
            st.download_button(
                label="Download Image",
                data=file,
                file_name=f"{pathlib.Path(uploaded_file.name).stem}_pxart.png",
                mime="image/png"
            )

    except Exception as e:
        st.error(f"An error occurred: {e}")

else:
    st.info("Upload an image from the sidebar to get started.")