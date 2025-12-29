## ColorSense Pro - Project Akhir (Enhanced)
========================================

---

**Aplikasi Pengenalan Pola Warna Berbasis Python**

Deskripsi Proyek
ColorSense Pro adalah aplikasi sederhana berbasis Python yang digunakan untuk **pengenalan pola warna** pada citra digital. Aplikasi ini memanfaatkan pengolahan citra untuk mengidentifikasi warna dominan pada sebuah gambar dan mengelompokkannya berdasarkan karakteristik warna tertentu.

Proyek ini dibuat sebagai bagian dari **tugas/project mata kuliah Pengenalan Pola**, dengan tujuan memahami konsep dasar ekstraksi ciri dan klasifikasi sederhana menggunakan warna.

---

## Tujuan Aplikasi
* Mengidentifikasi warna dominan pada sebuah gambar
* Menerapkan konsep dasar pengenalan pola berbasis warna
* Melatih pemahaman pengolahan citra digital menggunakan Python
* Mengimplementasikan hasil analisis dalam bentuk aplikasi sederhana

---

## Teknologi yang Digunakan
* **Python 3.x**
* **OpenCV**
* **NumPy**
* **Matplotlib** (opsional, untuk visualisasi)

---

## Struktur Folder
```
ColorSense_Pro/
│
├── dataset/              # Folder berisi data gambar uji
├── src/                  # Source code aplikasi
│   ├── preprocessing.py  # Tahap praproses citra
│   ├── feature.py        # Ekstraksi ciri warna
│   └── main.py           # Program utama
│
├── output/               # Hasil pengolahan dan klasifikasi
├── README.md             # Dokumentasi proyek
└── requirements.txt      # Daftar library yang dibutuhkan
```

---

## Cara Instalasi
1. **Clone repository dari GitHub**
   ```bash
   git clone https://github.com/2111102441176-create/ColorSense_Pro.git
   ```

2. **Masuk ke direktori proyek**
   ```bash
   cd ColorSense_Pro
   ```

3. **Install dependensi**
   ```bash
   pip install -r requirements.txt
   ```

---

## Cara Menjalankan Aplikasi

1. Pastikan gambar uji sudah tersedia di folder `dataset`
2. Jalankan program utama:

   ```bash
   python src/main.py
   ```
3. Hasil analisis warna akan ditampilkan di terminal dan/atau disimpan di folder `output`

---

## Contoh Output
* Warna dominan pada citra
* Kategori warna hasil klasifikasi
* Visualisasi citra (jika menggunakan matplotlib)

---

## Catatan
* Aplikasi ini masih bersifat sederhana dan dapat dikembangkan lebih lanjut
* Cocok untuk pembelajaran dasar pengenalan pola dan pengolahan citra
* Dapat dikembangkan dengan metode clustering atau machine learning

---