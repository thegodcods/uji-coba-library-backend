import pdfplumber


def extract_simple(pdf_path, txt_path):
    full_text = ""
    
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            
            if text:
                full_text += text + "\n" # newline antar halaman
    
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(full_text)
        
    print(f"Selesai! Teks disimpan di {txt_path}")

