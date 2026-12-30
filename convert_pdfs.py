import os
import fitz  # PyMuPDF

assets_dir = r"C:\Users\91700\.gemini\antigravity\scratch\portfolio\assets\images"

for filename in os.listdir(assets_dir):
    if filename.lower().endswith(".pdf"):
        pdf_path = os.path.join(assets_dir, filename)
        doc = fitz.open(pdf_path)
        
        # We'll just convert the first page to an image, as it's for a portfolio showcase
        page = doc.load_page(0)
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2)) # 2x zoom for better resolution
        
        image_filename = filename[:-4] + ".png"
        image_path = os.path.join(assets_dir, image_filename)
        
        pix.save(image_path)
        print(f"Converted {filename} to {image_filename}")
        doc.close()
