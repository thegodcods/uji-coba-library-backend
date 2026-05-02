# QuickHire: Automated CV Screening & Candidate Matching

## 📌 Deskripsi Proyek

**QuickHire** adalah sistem otomatisasi penyaringan CV dan pencocokan kandidat menggunakan NLP (Natural Language Processing) dan Semantic Similarity untuk mempercepat keputusan perekrutan.

Proyek ini dikembangkan oleh tim **QuickHire**, dengan fokus pada backend development untuk pipeline ekstraksi data dari dokumen PDF (CV) menjadi teks terstruktur yang siap diproses oleh model Deep Learning **IndoBERT**.

## 👤 Peran & Tanggung Jawab

- **Role**: Backend Developer
- **Fokus**:
  - Membangun pipeline ekstraksi teks dari PDF (baik berbasis teks maupun hasil scan/gambar).
  - Implementasi deteksi otomatis jenis PDF (Text-based vs Image-based).
  - Integrasi library OCR untuk menangani CV hasil scan.
  - Penyiapan data teks bersih untuk input model IndoBERT.

## 📂 Struktur Folder & Alur Program

UJI COBA LIBRARY/
│
── berkas_test/ # 📥 Folder Input: Berisi file PDF CV mentah
│ ├── CV1.pdf # Contoh PDF berbasis teks
│ ├── CV2_image.pdf # Contoh PDF hasil scan/gambar
│ └── ...
│
├── output_test/ # 📤 Folder Output: Hasil ekstraksi teks (.txt)
│ ├── CV1.txt
│ ├── CV2_image.txt
│ └── ...
│
├── main.py # 🚀 ENTRY POINT UTAMA (Orchestrator)
├── main1.py # ⚠️ Uji Coba Awal PyMuPDF (Tidak digunakan di produksi)
├── main2.py # Modul Ekstraksi PDF Berbasis Teks (pdfplumber)
├── main3.py # 🖼️ Modul Ekstraksi PDF Berbasis Gambar/OCR (pytesseract)
├── remove_output.py # Utility: Membersihkan isi folder output_test
├── requirements.txt # 📦 Daftar dependensi Python
└── README.md # 📖 Dokumentasi ini

### 🔄 Alur Kerja (`main.py`)

1. **List Direktori**: Sistem membaca semua file `.pdf` di folder `berkas_test/`.
2. **Deteksi Jenis PDF**: Setiap PDF dianalisis apakah berbasis **Teks** atau **Gambar/Scan**.
   - _Logika Deteksi_: Menggunakan heuristik keberadaan karakter alfanumerik pada halaman.
3. **Routing Ekstraksi**:
   - Jika **Text-based**: Diproses oleh fungsi di `main2.py` (menggunakan `pdfplumber` untuk akurasi layout tinggi).
   - Jika **Image-based**: Diproses oleh fungsi di `main3.py` (menggunakan `pytesseract` + `pdf2image` untuk OCR).
4. **Penyimpanan**: Hasil teks disimpan ke folder `output_test/` dengan nama file yang sesuai (`.txt`).

Catatan tentang main1.py: File ini berisi uji coba awal menggunakan pymupdf untuk ekstraksi teks langsung. Meskipun cepat, hasilnya kurang efektif dalam menjaga struktur layout CV yang kompleks dibandingkan pdfplumber. Oleh karena itu, main1.py tidak digunakan dalam alur utama (main.py), namun tetap disimpan sebagai referensi perbandingan performa.

## 🛠️ Instalasi & Konfigurasi Environment

Proyek ini memerlukan instalasi library Python serta software eksternal untuk mendukung fitur OCR.

### 1. Instalasi Dependensi Python

Pastikan Python 3.8+ sudah terinstall. Lalu jalankan:

```bash
pip install -r requirements.txt

```

### 2. Instalasi Software Eksternal (Wajib untuk OCR)

Karena modul main3.py menangani PDF gambar, Anda WAJIB menginstall dua software berikut di sistem operasi Windows Anda. Tanpa ini, program akan error saat memproses file scan.

#### A. Tesseract-OCR (Mesin Pengenal Teks)

Digunakan oleh library pytesseract untuk mengenali karakter dari gambar.

1. Download Installer: [UB-Mannheim Tesseract GitHub](https://github.com/UB-Mannheim/tesseract/wiki?spm=a2ty_o01.29997173.0.0.49f755fb8UqXhb)
2. Proses Instalasi:
   - Jalankan file .exe yang diunduh.
   - Saat muncul pilihan komponen (Choose Components), PENTING: Centang opsi "Additional language data" -> lalu pilih Indonesian (ind) dan English (eng). Ini agar OCR bisa membaca bahasa Indonesia dengan baik.
   - Selesaikan instalasi.
   - Catat path instalasi (default biasanya: C:\Program Files\Tesseract-OCR).
3. Verifikasi:
   - Buka CMD atau PowerShell.
   - Ketik: tesseract --version
   - Jika muncul nomor versi, instalasi berhasil.

#### B. Poppler (PDF Rendering Engine)

Digunakan oleh library pdf2image untuk mengubah halaman PDF menjadi gambar (PNG/JPG) sebelum di-proses oleh Tesseract.

1. Download Binary: Unduh release terbaru untuk Windows dari [Poppler for Windows by oschwartz10612](https://github.com/oschwartz10612/poppler-windows/releases/?spm=a2ty_o01.29997173.0.0.49f755fb8UqXhb). Pilih file zip terbaru (misal: Release-xx.xx.x-0.zip).
2. Ekstrak & Pindahkan:
   - Extract file zip tersebut.
   - Pindahkan folder hasil extract (misalnya bernama poppler-xx.xx.x) ke lokasi permanen yang mudah diakses.
   - Rekomendasi: Pindahkan ke C:\Tools\poppler atau D:\Tools\poppler.

3. Setting Environment Variable (PATH):
   - Tekan tombol Windows, ketik "env", lalu pilih "Edit the system environment variables".
   - Klik tombol "Environment Variables...".
   - Di bagian "System variables" (bawah), cari variabel bernama Path, lalu klik Edit.
   - Klik New, lalu tempelkan path menuju folder bin di dalam direktori poppler Anda.
     - ✅ Benar: C:\Tools\poppler\Library\bin (atau wherever you put it)\Library\bin
     - ❌ Salah: C:\Tools\poppler (Tanpa \Library\bin tidak akan bekerja!)
   - Klik OK pada semua jendela dialog untuk menyimpan perubahan.

4. Restart Terminal: Tutup semua jendela VS Code, CMD, atau PowerShell yang terbuka, lalu buka kembali. Ini wajib agar Windows mengenali perubahan PATH.
5. Verifikasi:
   - Buka terminal baru di VS Code.
   - Ketik: pdftoppm -h
   - Jika muncul daftar bantuan/command options, berarti Poppler sudah terdeteksi dengan benar.
