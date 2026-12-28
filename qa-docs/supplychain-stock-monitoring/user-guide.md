---
doc_type: user-guide
menu: supplychain-stock-monitoring
menu_name: "Dev - Stock Monitoring"
version: 1.1
last_updated: 2026-12-28
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.3
owner: QA - Yemima
status: review
---

# Dev - Stock Monitoring — Panduan Pengguna

**Siapa yang baca panduan ini:** tim gudang, tim stok, tim support  
**Menu di sistem:** SCM → Report → Dev - Stock Monitoring

---

## 1. Apa Itu & Kenapa Penting

Dev - Stock Monitoring menampilkan **stok di satu gudang secara rinci**, per catatan stok (per batch atau lokasi). Untuk tiap catatan kamu bisa melihat jumlah yang masuk, dipindah, terpakai, dipesan, dan yang masih tersedia.

Menu ini dipakai untuk menelusuri angka stok sampai ke asal-usulnya. Kata "Dev" di namanya menandakan menu ini masih dalam pengembangan dan pengujian intensif.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    IN[Barang masuk] --> ST[Catatan stok per gudang]
    TF[Transfer] --> ST
    OUT[Barang keluar] --> ST
    ST --> MON[Dev - Stock Monitoring]
    MON --> DET[Detail satu catatan stok]
```

**Versi teks (tanpa diagram):**

1. Setiap barang masuk, transfer, dan barang keluar yang disetujui mengubah catatan stok di gudang.
2. Menu ini menampilkan catatan-catatan stok itu untuk gudang yang kamu pilih.
3. Kamu bisa membuka detail satu catatan stok untuk melihat riwayat transaksinya.

Menu ini hanya untuk dilihat; angka stok tidak bisa diubah dari sini.

---

## 3. Sebelum Mulai (Flow Sebelum)

- Pastikan kamu punya izin melihat menu ini.
- Tentukan gudang yang mau dicek. Tabel baru muncul setelah gudang dipilih.

---

## 4. Setelah Selesai (Flow Sesudah)

- Hasil bisa diunduh lewat **Export All**.
- Dari detail catatan stok, kamu bisa membuka riwayat transaksi produk, sertifikat, dan produk pengganti (interchange).

---

## 5. Yang Perlu Diperhatikan

- **Kalau gudang belum dipilih dan Apply belum diklik,** tabel tidak muncul.
- **Menu ini tidak menampilkan harga.** Untuk melihat nilai stok, pakai menu Stock Monitoring Value di Accounting.
- **Kalau kamu menjalankan Export All lagi** sebelum export sebelumnya selesai, sistem menahan dengan pesan "Export process is running". Tunggu export sebelumnya selesai.
- **Export yang tertahan lebih dari 30 menit** otomatis direset.
- **Hasil Export All belum persis sama dengan tabel di layar.** Urutan kolomnya berbeda, dan kolom Last Move di file hanya berisi kode transaksi tanpa gudangnya. Perbaikannya sudah direncanakan. Sementara itu, bandingkan manual dengan tabel.
- **File export lebih dari 5.000 baris** diunduh dalam bentuk ZIP.
- **(TO-BE)** Lihat kolom **Purchase Inbound Date** dan **WH Inbound Date** untuk tahu stok mana yang akan keluar duluan. Lihat [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Report → Dev - Stock Monitoring**.
2. Pilih **Warehouse Name**, lalu klik **Apply**.
3. Cari SKU atau lokasi lewat filter kolom atau Advanced Filter.
4. Klik angka **Availability** yang berwarna biru untuk melihat rincian per colli.
5. Untuk mengunduh, buka panel **Export All** dan jalankan export. Pantau statusnya, lalu unduh saat statusnya Ready.
6. Untuk melihat riwayat satu catatan stok, buka detailnya. Di sana ada tab **Product Trx History**, **Certificate**, dan **Product Interchange**.

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Arti kolom angka:**
  - **Inbound** = jumlah yang diterima.
  - **Transfer** = jumlah yang sudah dipindah.
  - **Used** = jumlah yang sudah keluar.
  - **All Reserved** = jumlah yang sedang dipesan transaksi lain.
  - **Availability** = yang masih bisa dipakai (dulu bernama Stock WH).
  - **On Hand** = yang secara fisik masih ada.
- **Latest Calculation** di atas tabel menunjukkan kapan stok terakhir dihitung ulang. Kalau kosong, perhitungan belum berjalan.
- **Beda dengan Real Stock?** Real Stock menjumlahkan stok per SKU, gudang, dan lokasi. Menu ini lebih rinci, per catatan stok.
- **Kode Sales Return (SR-…) di kolom Inbound Ref.** atau di header detail bisa diklik dan membuka halaman Sales Return itu.
- **Availability minus atau aneh?** Cek persetujuan transaksi dan transfer yang masih dalam perjalanan.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Stock Monitoring Value](../accounting-stock-monitoring-value/), [Real Stock](../supplychain-real-stock/)
