# Laporan Debugging: Bug PPN

**Nama:** [Muhammad Ariandra Anugrah]
**NIM:** [2411102441273]

## 1. Identifikasi Masalah
* **Skenario:** Menghitung diskon 10% untuk harga 1000.
* **Ekspektasi:** 900.0 (1000 - 100).
* **Hasil Aktual:** 990.0 (Salah, terlalu tinggi).

## 2. Proses Penelusuran (Trace Log)
Saya mengaktifkan `pdb.set_trace()` dan melakukan langkah berikut:

1.  Eksekusi berhenti di awal fungsi.
2.  `n` (Next): Menghitung `jumlah_diskon`. Nilai: 100.0 (Benar).
3.  `n` (Next): Menghitung `harga_setelah_diskon`. 
    * Cek nilai: `p harga_setelah_diskon` -> **900.0** (Masih Benar).
4.  `n` (Next): Masuk ke baris perhitungan `harga_akhir`.
5.  `n` (Next): Baris dieksekusi.
    * Cek nilai: `p harga_akhir` -> **990.0000001** (SALAH).

## 3. Kesimpulan & Perbaikan
**Akar Masalah:** Ditemukan baris kode tambahan `* 1.1` yang secara tidak sengaja menambahkan pajak 10% setelah diskon dipotong.

**Perbaikan:** Menghapus baris pengali `* 1.1` tersebut agar hasil kembali sesuai logika bisnis (900.0).