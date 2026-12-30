import fitz
import sys

pdf_path = r"c:\Users\91700\Documents\VIKASH RESUME\NEW\VIKASH_GUPTA_.pdf"

try:
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    print("--- RESUME TEXT ---")
    print(text)
    doc.close()
except Exception as e:
    print("Error reading PDF:", e)
