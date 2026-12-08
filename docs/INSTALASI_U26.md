# Uji pemasangan ulang oleh anggota lain

Status: belum dijalankan. Anggota selain penyusun mengoperasikan sendiri,
pengamat mencatat bantuan, durasi dan kendala. Paket siap diikuti bukan bukti
bahwa pemasangan ulang telah berhasil. Gunakan folder baru dan layanan terpisah.

1. Ekstrak paket. Pastikan Docker Desktop berjalan. Pertahankan lingkungan demo
   pada10119. Proyek contoh ini bernama atk-u26 dan memakai localhost10129.
2. Salin .env.example menjadi .env dan ganti placeholder dengan kata sandi lokal.
   Buat folder config; salin config.example menjadi config/odoo.conf dan ganti
   master password. Password database, master dan akun login mempunyai fungsi
   berbeda. Pengisi menyimpan nilainya secara privat.
3. Buka terminal pada folder paket dan jalankan `docker compose up -d`.
   Tunggu app dan db siap. Jika port10129 sedang digunakan, catat dan sesuaikan
   port lokal contoh sebelum menjalankan; jangan menghapus container/volume lama.
4. Buka http://localhost:10129/web/database/manager. Buat database baru atk_u26
   tanpa demo bawaan. Gunakan master password dari config. Buat admin lokal.
5. Aktifkan Sales dan Inventory. Aktifkan developer mode, perbarui Apps List,
   hapus filter Apps bila perlu, cari ATK Order Validation, pasang dan pastikan
   versi19.0.1.3.0. Restart aplikasi: `docker compose restart odoo`.
6. Atur Toko ATK Simulasi, Indonesia, IDR. Masukkan10produk dan5pelanggan dari
   data acuan. Harga angka3000 tanpa titik ribuan. Goods, Sales dan Track
   Inventory aktif; pajak kosong. Reference pelanggan CUST-001 sampai005.
7. Administrator Inventory memasukkan stok awal sesuai CSV dan Apply. Cek On
   Hand. Pemasukan manual dibedakan dari importer; jika melakukan Import,
   petakan field dan Test terlebih dahulu, catat hasil sebenarnya.
8. Buat penjualan_atk: Sales Own Documents Only, Products View, Inventory No.
   Buat gudang_atk: Inventory User, Products View, Sales No. Jangan memberi
   Inventory Administrator kepada kedua akun. Set password privat.
9. Jalankan demo baru: penjualan membuat Pelanggan Simulasi1, Pulpen biru1,
   harga3000, confirm; gudang mencari Source Document yang sama dan menyerahkan1
   sampai Done. Periksa saldo Pulpen biru49 dari50 dan Delivered1. Catat nomor
   aktual; jangan menyalin nomor demo lama sebagai hasil pemasangan baru.
10. Coba confirm draf tanpa barang: harus ditolak. Pada delivery lain Demand2,
    coba Quantity1/3: harus ditolak sebelum Quantity2 diproses. Akun gudang
    mengubah Counted harus ditolak. Ambil bukti tanpa password.
11. Setelah master/peran ada, suite rollback opsional dapat dijalankan melalui
    Odoo shell. Pada PowerShell, gunakan `Get-Content -Raw tests/test_atk_guard.py
    | docker compose exec -T odoo /entrypoint.sh odoo shell -d atk_u26 --no-http`.
    Semua tes harus ditelaah hasilnya; jangan menjalankan skrip historical pada
    database baru karena memerlukan snapshot dokumen/saldo tertentu.
12. Catat kode penguji, tanggal, versi/digest image, versi modul, waktu, bantuan,
    kendala, hasil demo dan penolakan. Hentikan timer ketika rangkaian selesai;
    waktu mengunduh image dicatat terpisah jika mengganggu perbandingan.

Membuka Sales: klik ikon aplikasi berbentuk petak di kiri atas lalu pilih Sales.
Sales adalah nama aplikasi, bukan kolom di formulir. Jika sudah ada menu Sales
di atas, buka Orders lalu Quotations. Petunjuk ini diperjelas dari bantuan yang
diperlukan penguji U25. Akun gudang membuka Inventory dan Operations/Deliveries.

Setelah kegiatan, keluaran dan catatan diserahkan untuk pemeriksaan. Jangan
menyatakan U26 lulus bila hanya asisten yang menjalankan atau hanya restore.
