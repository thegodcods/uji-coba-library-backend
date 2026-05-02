import pytesseract
from pdf2image import convert_from_path
import os

# KONFIGURASI PENTING UNTUK WINDOWS
# Ganti path ini dengan lokasi instalasi Tesseract di komputermu
pytesseract.pytesseract.tesseract_cmd = r'E:\data\tesseract\tesseract.exe'

def extract_text_from_image_pdf(pdf_path, output_txt="hasil_ocr.txt"):
    print("Sedang mengkonversi PDF ke Gambar...")
    
    # 1. Konversi PDF ke list of images (DPI 300 agar teks jelas)
    try:
        pages = convert_from_path(pdf_path, dpi=300)
    except Exception as e:
        print(f"Gagal memproses PDF. Pastikan Poppler sudah diinstall & ada di PATH.")
        print(f"Error: {e}")
        return

    full_text = ""
    total_pages = len(pages)
    
    print(f"Memproses {total_pages} halaman dengan OCR...")

    # 2. Loop setiap halaman gambar
    for i, page in enumerate(pages):
        print(f"Memproses halaman {i+1}/{total_pages}...")
        
        # 3. Lakukan OCR
        # lang='ind+eng' artinya deteksi Bahasa Indonesia dan Inggris
        text = pytesseract.image_to_string(page, lang='ind+eng')
        
        full_text += f"\n--- Halaman {i+1} ---\n"
        full_text += text + "\n"

    # 4. Simpan ke file
    with open(output_txt, "w", encoding="utf-8") as f:
        f.write(full_text)
        
    print(f"Selesai! Teks disimpan di {output_txt}")

