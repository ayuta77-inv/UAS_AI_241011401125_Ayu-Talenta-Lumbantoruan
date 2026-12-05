# Sistem Pakar Skrining Risiko Awal Paparan Rokok pada Pekerja

**UAS Kecerdasan Buatan - Universitas Pamulang**

- Nama: Ayu Talenta Lumbantoruan

- NIM: 241011401125

- Kelas: 05TPLP028

- Dosen: Hardiansyah S.Kom., M.M., M.Kom.

Aplikasi web prototipe akademik berbasis **Python (Flask)** untuk skrining risiko awal gangguan pernapasan terkait paparan asap rokok (aktif/pasif) pada pekerja, menggunakan **Forward Chaining** dan **Certainty Factor (CF)**, serta memberikan rekomendasi pencegahan dini.

## Fitur & Spesifikasi

- 12 fakta/gejala (`F01`-`F12`) dengan skala keyakinan pengguna 0.0-1.0.
- 12 aturan IF-THEN (`R01`-`R12`) dengan operator AND (min) dan OR (max), bobot `CF_pakar`, dan aturan tanda bahaya (red flag).
- 5 tingkat kesimpulan (`K1`-`K5`) beserta rekomendasi pencegahan.
- Menampilkan aturan aktif, perhitungan CF, jejak langkah inferensi, validasi input, preset skenario uji, dan fitur reset.
- Aturan red flag (R10) diprioritaskan: bila aktif, K5 menjadi kesimpulan utama.

## Cara Menjalankan

1. Pastikan Python 3.9+ sudah terpasang.
2. Buka terminal di folder proyek, lalu pasang dependensi:
   `pip install -r requirements.txt`
3. Jalankan aplikasi:
   `python app.py`
4. Buka `http://127.0.0.1:5000` di browser.
5. Isi form, atau klik salah satu contoh uji cepat di bagian atas halaman, lalu klik **Proses Penalaran**.

## Contoh Input

Lima skenario uji tersedia sebagai tombol preset di halaman utama (Uji 1 sampai Uji 5), masing-masing menghasilkan kesimpulan K1 sampai K5.

## Struktur Proyek

```text
sistem-pakar-risiko-rokok/
├── app.py
├── requirements.txt
├── README.md
└── templates/
    └── index.html
```

## Sumber Pengetahuan

- Hidayat, A. & Gumilang, G. (2017). Sistem Pakar Diagnosis Penyakit yang Disebabkan oleh Rokok dengan Metode Forward Chaining. Jurnal Teknik Informatika, 05(2), 1-10.
- Njoo, S., Gunadi, K. & Palit, H. N. [tahun]. Sistem Pakar Pendiagnosa Infeksi Saluran Pernafasan Akut (ISPA) dengan Metode Forward Chaining dan Certainty Factor. Universitas Kristen Petra.
- Shortliffe, E. H. & Buchanan, B. G. (1975). A model of inexact reasoning in medicine. Mathematical Biosciences, 23(3-4), 351-379.

Nilai `CF_pakar` merupakan estimasi penulis berdasarkan kajian literatur dan belum divalidasi oleh pakar medis/K3.

## Pernyataan Penggunaan AI Generatif

Claude (Anthropic) digunakan sebagai alat bantu untuk [sebutkan tujuan, misalnya: memeriksa kesesuaian proyek dengan panduan UAS, memperbaiki logika prioritas red flag, dan menyusun README].

## Batasan Sistem

Prototipe akademik ini hanya alat bantu skrining risiko awal dan edukasi pencegahan; bukan pengganti pemeriksaan maupun diagnosis tenaga medis profesional. Aplikasi tidak menyimpan data pengguna.
