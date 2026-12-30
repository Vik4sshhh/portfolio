import os
import shutil
import fitz

cert_files = [
    r"c:\Users\91700\Documents\Certification vikash\CertificateOfCompletion_Marketing Foundations 2022.pdf",
    r"c:\Users\91700\Documents\Certification vikash\CertificateOfCompletion_What Is Generative AI.pdf",
    r"c:\Users\91700\Documents\Certification vikash\NASBA CertificateOfCompletion_What Is Generative AI.pdf",
    r"c:\Users\91700\Documents\Certification vikash\NASBA SEO CertificateOfCompletion_SEO Foundations.pdf",
    r"c:\Users\91700\Documents\Certification vikash\PMI CertificateOfCompletion_Marketing Foundations 2022 (1).pdf",
    r"c:\Users\91700\Documents\Certification vikash\SEO LINKEDCertificateOfCompletion_SEO Foundations.pdf"
]

dest_dir = r"C:\Users\91700\.gemini\antigravity\scratch\portfolio\assets\images"

for cert in cert_files:
    if os.path.exists(cert):
        # copy to assets directory
        filename = os.path.basename(cert)
        dest_pdf = os.path.join(dest_dir, filename)
        shutil.copy2(cert, dest_pdf)
        
        # convert to image
        doc = fitz.open(dest_pdf)
        page = doc.load_page(0)
        pix = page.get_pixmap(matrix=fitz.Matrix(1.5, 1.5)) # 1.5x zoom
        
        image_filename = filename[:-4] + ".png"
        image_path = os.path.join(dest_dir, image_filename)
        pix.save(image_path)
        print(f"Converted {image_filename}")
        doc.close()
    else:
        print(f"File not found: {cert}")
