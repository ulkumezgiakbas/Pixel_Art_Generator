# 🎨 Pixel Art Generator

**TR:**  
Pixel Art Generator, görselleri küçültüp renk paletini azaltarak ve tekrar büyüterek retro **8-bit pixel-art** görünümü elde etmenizi sağlar. Hem **CLI aracı** hem de **Streamlit arayüzü** içerir.  

**EN:**  
Pixel Art Generator converts images into retro **8-bit pixel-art** style by downscaling, palette quantization, and nearest-neighbor upscaling. Includes both a **CLI tool** and a **Streamlit web app**.  

---

## ✨ Features
- 🖥️ CLI tool for batch conversion  
- 🌐 Streamlit drag-and-drop web app  
- 🎨 Adjustable palette size, blocks, scale  
- ⚡ Dithering (Floyd–Steinberg) & blur options  
- 🔲 Optional grid overlay  

---

## 🛠️ Tech Stack
- Python 3.10+  
- Pillow  
- NumPy  
- Streamlit  

---

## 🚀 Installation
git clone https://github.com/ulkumezgiakbas/Pixel_Art_Generator
cd PixelArtGenerator
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

---

Streamlit
streamlit run streamlit_app.py
# → http://localhost:8501

---

Project Structure

PixelArtGenerator/
├── pixel_art.py        # CLI tool
├── streamlit_app.py    # Streamlit UI
├── requirements.txt
├── samples/            # input images
├── output/             # generated pixel art
└── assets/             # screenshots, logo

<img width="1918" height="815" alt="Screenshot 2025-09-01 at 07 30 49" src="https://github.com/user-attachments/assets/f8c467aa-a8dc-4e60-85b6-50c524ce7fc0" />
<img width="1512" height="1512" alt="img" src="https://github.com/user-attachments/assets/ca5e386d-f708-48be-b7dd-4d9e998208fd" />
