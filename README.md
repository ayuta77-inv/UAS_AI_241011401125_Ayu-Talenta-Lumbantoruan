# Sistem Pakar Skrining Risiko Awal Paparan Rokok pada Pekerja

**UAS Kecerdasan Buatan - Universitas Pamulang**
Nama: Ayu Talenta Lumbantoruan | NIM: 241011401125 | Kelas: 05TPLP028 | Dosen: Hardiansyah, S.Kom., M.M., M.Kom.

Aplikasi web prototipe akademik berbasis **Python (Flask)** untuk skrining risiko awal gangguan pernapasan terkait paparan asap rokok (aktif/pasif) pada pekerja, menggunakan **Forward Chaining** dan **Certainty Factor (CF)**, serta memberikan rekomendasi pencegahan dini.

## Fitur & Spesifikasi

- 12 fakta/gejala (`F01`-`F12`) dengan skala keyakinan pengguna `0.0`-`1.0`.
- 12 aturan IF-THEN (`R01`-`R12`) dengan operator AND (min) dan OR (max), bobot `CF_pakar`, serta aturan tanda bahaya (red flag).
- 5 tingkat kesimpulan (`K1`-`K5`) beserta ringkasan kondisi dan rekomendasi pencegahan awal.
- Menampilkan aturan aktif, perhitungan CF, jejak langkah inferensi, validasi input, preset skenario uji cepat (Uji 1 sampai Uji 7), dan fitur reset.
- Aturan red flag (R10) diprioritaskan: bila aktif, K5 menjadi kesimpulan utama terlepas dari nilai CF kesimpulan lain.

## Cara Menjalankan

1. Pastikan Python 3.9+ sudah terpasang.
2. Buka terminal di folder proyek, lalu pasang dependensi:
   `pip install -r requirements.txt`
3. Jalankan aplikasi:
   `python app.py`
4. Buka `http://127.0.0.1:5000` di browser.
5. Isi form, atau klik salah satu tombol preset uji cepat di bagian atas halaman, lalu klik **Proses Penalaran**.

## Contoh Input

Tujuh skenario uji cepat tersedia sebagai tombol preset di halaman utama (Uji 1 sampai Uji 7), mencakup variasi tingkat risiko K1 sampai K5, kasus red flag dengan keyakinan rendah, hingga seluruh gejala bernilai maksimum (`1.0`).

## Struktur Proyek

sistem-pakar-risiko-rokok/
- app.py
- requirements.txt
- README.md
- templates/
  - index.html

## Sumber Pengetahuan

- Hidayat, A., & Gumilang, G. (2017). Sistem pakar diagnosis penyakit yang disebabkan oleh rokok dengan metode forward chaining. Jurnal Teknik Informatika, 5(2), 1-10.
- Njoo, S., Gunadi, K., & Palit, H. N. (t.t.). Sistem pakar pendiagnosa infeksi saluran pernafasan akut (ISPA) dengan metode forward chaining dan certainty factor. Universitas Kristen Petra.
- Shortliffe, E. H., & Buchanan, B. G. (1975). A model of inexact reasoning in medicine. Mathematical Biosciences, 23(3-4), 351-379.

Nilai `CF_pakar` merupakan estimasi penulis berdasarkan kajian literatur dan belum divalidasi oleh pakar medis/K3.

## Pernyataan Penggunaan AI Generatif

Perancangan draf awal struktur basis pengetahuan, logika inferensi Forward Chaining dan Certainty Factor, serta antarmuka aplikasi web pada proyek ini dibantu menggunakan AI generatif (Gemini dan Claude). Alat bantu AI juga digunakan untuk memeriksa kesesuaian proyek dengan panduan UAS, merapikan logika prioritas tanda bahaya (red flag), memverifikasi hasil skenario uji terhadap kode, serta membantu menyusun README dan pembaruan laporan. Seluruh kode program, bobot aturan, pengujian skenario, serta dokumentasi telah diperiksa, dijalankan, diverifikasi, dan disesuaikan secara mandiri oleh penulis.

## Batasan Sistem

Prototipe akademik ini hanya alat bantu skrining risiko awal dan edukasi pencegahan; bukan pengganti pemeriksaan maupun diagnosis tenaga medis profesional. Aplikasi tidak menyimpan data pengguna.
```[cite: 1, 3, 5, 7, 8, 9]

Boleh klik butang salin di penjuru blok tersebut, tampal ke `README.md`, simpan, dan *push* ke GitHub. Selepas ini, kita boleh teruskan dengan bahagian **Daftar Isi** pada laporan jika sedia.