import pdfplumber
import re, os

from main2 import extract_simple
from main3 import extract_text_from_image_pdf
def detect_pdf_type_pdfplumber(pdf_path, threshold=0.5):
    """
    Mendeteksi apakah PDF berbasis Teks atau Gambar menggunakan pdfplumber.
    
    Args:
        pdf_path: Path ke file PDF.
        threshold: Batas persentase halaman berisi teks untuk dianggap 'text-based'.
                   Default 0.5 (50%).
    
    Returns:
        'text' jika mayoritas halaman berisi teks.
        'image' jika mayoritas halaman kosong dari segi teks (hasil scan/gambar).
    """
    try:
        with pdfplumber.open(pdf_path) as pdf:
            total_pages = len(pdf.pages)
            text_pages_count = 0
            
            # Regex untuk mendeteksi karakter alfanumerik (huruf/angka)
            # Mengabaikan spasi, newline, atau karakter kontrol lainnya
            meaningful_pattern = re.compile(r'[a-zA-Z0-9]')
            
            print(f"Menganalisis {total_pages} halaman...")

            for i, page in enumerate(pdf.pages):
                # Ekstrak teks
                text = page.extract_text()
                
                # Cek 1: Jika extract_text mengembalikan None, berarti kosong
                if text is None:
                    continue
                
                # Cek 2: Cari apakah ada minimal satu huruf/angka di teks tersebut
                # Kadang PDF punya header/footer kosong yang terdeteksi sebagai string spasi
                if meaningful_pattern.search(text):
                    text_pages_count += 1
                    
        # Hitung rasio
        if total_pages == 0:
            return 'image'
            
        ratio = text_pages_count / total_pages
        
        print(f"Statistik: {text_pages_count} dari {total_pages} halaman mengandung teks berarti.")
        print(f"Rasio halaman teks: {ratio:.2f}")

        if ratio >= threshold:
            return 'text'
        else:
            return 'image'

    except Exception as e:
        print(f"Terjadi error saat membaca PDF: {e}")
        return 'error'

# --- Contoh Penggunaan ---

def main ():
    pdf_path = "berkas_test/"
    output_path = "output_test/"

    for filename in os.listdir(pdf_path):
        if filename.endswith(".pdf"):
            pdf_file = os.path.join(pdf_path, filename)
            result = detect_pdf_type_pdfplumber(pdf_file)
            if result == 'text':
                output_file = os.path.join(output_path, filename.replace(".pdf", ".txt"))
                extract_simple(pdf_file, output_file)
            elif result == 'image':
                output_file = os.path.join(output_path, filename.replace(".pdf", ".txt"))
                extract_text_from_image_pdf(pdf_file, output_file)
            else:
                print(f"PDF {filename} tidak dapat diidentifikasi.")

if __name__ == "__main__":
    main()