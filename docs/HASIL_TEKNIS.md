# Hasil teknis per skenario

Rencana27ID. Lulus pada cakupan yang dinyatakan25, parsial1, belum dijalankan1. Subkasus17+8, assertion restore30 dan454file tidak ditambahkan sebagai ID. Kegagalan sebelum perbaikan tetap disimpan.

| ID | Skenario | Status | Bukti dan batas |
|---|---|---|---|
| U-01 | Master dan stok | Parsial | Master10barang/5pelanggan dan saldo diaudit. Data dimasukkan manual; jalur importer pada rencana belum diuji. |
| U-02 | Pesanan normal | Lulus | S00001 total13500 dan S00002 total8000, B01-B05. |
| U-03 | Pelanggan kosong | Lulus | B19 field Customer wajib; formulir baru tidak berhasil dikonfirmasi. |
| U-04 | Rincian kosong | Lulus uji ulang | S00011 tetap Quotation saat kosong ditolak, B13. |
| U-05 | Jumlah tidak positif | Lulus uji ulang | Nol/negatif ditolak, positif diterima, B14-B16. Variasi ATK-002, bukan ATK-001 pada contoh blueprint. |
| U-06 | Konfirmasi dan reservasi | Lulus | S00016/WH7 physical48 reserved1 forecast47 sebelum pengiriman; JSON U06/U19 dan B20-B22. |
| U-07 | Stok kurang | Lulus jalur batal | ATK-008 demand16 stok15 ditunda/dibatalkan, B11-B12. Tidak membuktikan semua jalur pencegahan stok negatif. |
| U-08 | Integrasi dokumen | Lulus | Referensi pelanggan, barang dan jumlah S00002 ke WH2 cocok, B03-B04/B08. |
| U-09 | Penyerahan penuh | Lulus | Dua demo selesai dan perubahan stok sesuai hitungan, B01-B05. |
| U-10 | Jumlah tidak sesuai | Lulus uji ulang | B27 kegagalan awal tetap disimpan; B28-B31 jumlah1/3 ditolak untuk demand2 dan jumlah2 diterima. |
| U-11 | Validasi berulang | Lulus | Regresi17 dan uji actual WH18 Done di additional_technical_results: tidak mengurangi stok dua kali. |
| U-12 | Status | Lulus | Status dibedakan dari bukti draf S00011, Sales Order S00033/S00038 dengan delivery Done, serta S00016/WH7 Cancelled. |
| U-13 | Perubahan draf | Lulus | S00011 draf dikoreksi nol/negatif/positif sebelum konfirmasi; B13-B16. |
| U-14 | Kode duplikat | Lulus prosedural | Validator menerima10kode unik dan menolak duplikat ATK-001; bukan constraint otomatis Odoo. |
| U-15 | Batal sebelum selesai | Lulus | S00016/WH7 batal; reserve lepas, physical/forecast48; U15 screenshots dan regresi. |
| U-16 | Batal setelah selesai | Lulus | Pembatalan normal actual WH18 Done ditolak/jejak tetap utuh, stock43 pada snapshot tes; additional_technical_results. |
| U-17 | Rekap | Lulus pada fixture ORM | Tiga Done dan satu Cancelled,9unit nilai29000; query domain Done dan hitungan independen cocok. Bukan uji antarmuka laporan bawaan. |
| U-18 | Penjualan mengubah stok | Lulus | B32 UI Access Error, Counted write dan Apply juga ditolak melalui server. |
| U-19 | Penjualan memvalidasi | Lulus uji ulang | BUG005 direct validate penjualan sempat lolos dalam rollback; guard1.2 menolak, WH7 tetap Ready physical48. |
| U-20 | Gudang mengubah harga atau akun | Lulus | Gudang menulis harga, pengguna lain, dan parameter sistem ditolak. Tidak mencakup seluruh endpoint konfigurasi. |
| U-21 | Gudang menyesuaikan stok | Lulus uji ulang | Create/write/auto-apply/Apply quant ditolak gudang; admin tetap boleh, B18 dan regresi. |
| U-22 | Fungsi sah per peran | Lulus | Penjualan confirm dan membaca stok; gudang menyerahkan; admin adjustment sah. B03-B05/B30/B33-B36 serta server. |
| U-23 | Backup | Lulus | Backup guard1.3 ZIP CRC baik, dump dan454file filestore. Arsip privat di luar paket. |
| U-24 | Restore | Lulus | Restore baru atk_verify_13_20261023:30assertion, lampiran sintetis,454hashfilestore,17regresi lulus. |
| U-25 | Panduan | Lulus dengan bantuan | Satu anggota T01 menyelesaikan3tugas120/60/48detik; bantuan Sales pada tugas1; panduan direvisi. B33-B36. |
| U-26 | Pemasangan ulang | Belum dijalankan | Anggota selain penyusun belum menjalankan pemasangan ulang dari paket. Restore oleh asisten bukan bukti U26. |
| U-27 | Perlindungan paket | Lulus pada paket ini | Audit daftar berkas, placeholder secret, pemisahan dump privat, screenshot crop sintetis dan kode peserta. Manifest hash paket tersedia. |

U01 tetap parsial karena metode pemasukan manual berbeda dari rencana importer. U26 belum selesai. Kelulusan18skenario kritis berlaku pada jalur dan fixture yang dinyatakan, bukan audit keamanan menyeluruh. U17 memakai query ORM dan hitungan fixture; antarmuka rekap bagi peserta belum diukur. U27 berlaku untuk isi paket ini, bukan seluruh komputer atau akun cloud.
