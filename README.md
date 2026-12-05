# Sistem Pakar Skrining Risiko Awal Paparan Rokok pada Pekerja

**UAS Kecerdasan Buatan - Universitas Pamulang**
Nama: Ayu Talenta Lumbantoruan

NIM: 241011401125

Kelas: 05TPLP028

Dosen: Hardiansyah, S.Kom., M.M., M.Kom.

Aplikasi web prototipe akademik berbasis **Python (Flask)** untuk skrining risiko awal gangguan pernapasan terkait paparan asap rokok (aktif/pasif) pada pekerja, menggunakan **Forward Chaining** dan **Certainty Factor (CF)**, serta memberikan rekomendasi pencegahan dini.

## Fitur & Spesifikasi

- 12 fakta/gejala (`F01`-`F12`) dengan skala keyakinan pengguna `0.0`-`1.0`.
- 18 aturan IF-THEN (`R01`-`R18`), termasuk fakta turunan `P1` (R13-R15) yang dipakai R16, dengan operator AND (min) dan OR (max), bobot `CF_pakar`, serta aturan tanda bahaya (red flag).
- 5 tingkat kesimpulan (`K1`-`K5`) beserta ringkasan kondisi dan rekomendasi pencegahan awal.
- Menampilkan aturan aktif, perhitungan CF, jejak langkah inferensi, validasi input, preset skenario uji cepat (Uji 1 sampai Uji 7), dan fitur reset.
- Tanpa red flag, dipilih tingkat risiko tertinggi dengan CF >= 0.2; K1 hanya bila semua fakta 0.
- Validasi konsistensi: G02 memerlukan G01; G05 memerlukan G01, G03, atau G04.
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

uas_ai_241011401125/

- app.py
- requirements.txt
- README.md
- templates/
  - index.html

## Sumber Pengetahuan

- Hidayat, A., & Gumilang, G. (2017). Sistem pakar diagnosis penyakit yang disebabkan oleh rokok dengan metode forward chaining. Jutekin (Jurnal Teknik Informatika), 5(2). https://jurnal.stmik-dci.ac.id/index.php/jutekin/article/view/179
- Njoo, S., Gunadi, K., & Palit, H. N. (t.t.). Sistem pakar pendiagnosa infeksi saluran pernafasan akut (ISPA) dengan metode forward chaining dan certainty factor. Universitas Kristen Petra.
- Buchanan, B. G., & Shortliffe, E. H. (1984). Rule-based expert systems: The MYCIN experiments. Addison-Wesley.
- Shortliffe, E. H., & Buchanan, B. G. (1975). A model of inexact reasoning in medicine. Mathematical Biosciences, 23(3-4), 351-379.

Nilai `CF_pakar` merupakan estimasi penulis berdasarkan kajian literatur dan belum divalidasi oleh pakar medis/K3.

## Pernyataan Penggunaan AI Generatif

Draf awal basis pengetahuan, logika inferensi, dan antarmuka dibantu AI generatif (Gemini dan Claude). Claude juga digunakan untuk meninjau kesesuaian dengan panduan UAS, merevisi kode (aturan R13-R18, fakta turunan P1, aturan keputusan, validasi input), menjalankan skenario uji, serta menyusun README dan laporan. Penulis bertanggung jawab memeriksa dan memahami seluruh kode, bobot, dan hasil uji.

## Batasan Sistem

Prototipe akademik ini hanya alat bantu skrining risiko awal dan edukasi pencegahan; bukan pengganti pemeriksaan maupun diagnosis tenaga medis profesional. Aplikasi tidak menyimpan data pengguna.

