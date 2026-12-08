# Toko ATK Simulasi — Kelompok 10

Proyek Manajemen Proyek kelas G. Sistem menghubungkan pesanan dan persediaan pada toko alat tulis simulasi menggunakan Odoo Community 19, PostgreSQL 15, modul Sales dan Inventory, serta modul tambahan `atk_guard` 19.0.1.3.0.

## Isi repositori

- [Laporan B10 (Word)](docs/B10_Pengembangan%20dan%20Evaluasi%20Sistem%20Pengelolaan%20Pesanan%20dan%20Persediaan%20pada%20Toko%20ATK%20Simulasi%20Menggunakan%20Odoo%20ERP.docx)
- [Modul Odoo](addons/atk_guard)
- [Data dan gambar produk demo](data)
- [Panduan pemasangan dan demonstrasi](docs/INSTALASI_U26.md)
- [Ringkasan hasil uji teknis](docs/HASIL_TEKNIS.md), [cakupan sistem](docs/BATASAN.md), dan [skrip uji](tests)

## Menjalankan proyek

Mulai dari [panduan pemasangan](docs/INSTALASI_U26.md). Buat `.env` dari `.env.example` dan `config/odoo.conf` dari `config.example`. Isi kata sandi lokal sebelum menjalankan `docker compose up -d`. Lingkungan Docker terpisah ini menggunakan [localhost:10129](http://localhost:10129). Buat basis data baru, aktifkan Sales dan Inventory, pasang `atk_guard`, lalu masukkan data demo dari folder [data](data) sesuai panduan.

Lihat [pemberitahuan sumber dan lisensi](LICENSE_NOTICE.md) untuk informasi komponen.
