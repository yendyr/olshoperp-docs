---
doc_type: knowledge-base-companion
menu: accounting-settlement-upload
menu_name: "Instant Settlement"
parent: knowledge-base.md
version: 2.7
last_updated: 2026-12-23
owner: QA - Yemima
status: review
audience: operator
---

# Instant Settlement — Format File per Platform

Bagian dari [knowledge-base.md](./knowledge-base.md) v2.7. Berisi §5 dan FAQ seputar format file. Isi dipindah utuh tanpa perubahan (23 Des 2026) supaya KB utama di bawah batas 250 baris.

---

## 5. Format File per Platform

> ⚠️ **Upload hanya `.csv`** — bukan Excel. Order ID TikTok/Shopee berupa angka panjang; Excel mengubahnya jadi `1.23E+17` sehingga order tidak ketemu dan **seluruh batch gagal**.

### Shopee
- **File:** export Seller Centre tab/sheet **Penghasilan** → **simpan sebagai CSV** (bukan Excel).  
  Sample struktur: [Template Settlement Shopee](https://docs.google.com/spreadsheets/d/1kgz3P6ucScl4Uxr6iiZOa8bbV2d0OdooZU4JTD5qmaw/edit?usp=sharing)
- **Header kolom:** di **baris ke-3** file (bukan baris 1)
- **Hanya baris order:** kolom **`Lihat berdasarkan`** = **`Order`**. Baris Produk / detail lain **diabaikan**
- **Kolom wajib (di baris Order):** `No. Pesanan`, `Tanggal Dana Dilepaskan`, `Total Penghasilan`
- **Format tanggal:** `Y-m-d` (contoh: `2026-06-19`)
- **Biaya lain:** Settlement Mapping — nama kolom harus sama dengan judul di baris 3; nilai diambil dari baris Order
- **Format lama** (sheet Income / tanpa filter Order) **tidak dipakai lagi** — upload ulang dengan export Penghasilan baru

### TikTok Shop
- **File:** export native TikTok Seller (sheet **Order details**) → **simpan sebagai CSV**
- **Kolom wajib:** `Order/Adjustment ID`, `Order Settled Time`, `Total Settlement Amount`
- **Format tanggal:** `Y/m/d` (contoh: `2026/06/19`)
- **Download Template** di menu: file contoh statis **belum tersedia** — gunakan export resmi TikTok

### Lazada
- **File:** export native (sheet **Transaction Overview**)
- **Kolom wajib:** `Order No.`, `Transaction Date`, `Amount`
- **Format tanggal:** `d-M-Y` (contoh: `19-Jun-2026`)
- **Khusus:** banyak baris per order (per `Fee Name`) — sistem menjumlahkan otomatis

### Others (Sales Order General)

Template settlement untuk order **General** (bukan marketplace). **Tidak** pakai Settlement Mapping — biaya/diskon lewat kolom master Other Cost / Other Discount.

- **File:** menu Import → Download Template (pilih **Store Others** dulu)
- **Kolom wajib:** `Order Number` (= **kode SO internal**), `Date Settled` (`d-m-Y`), `Total`
- **Kolom dinamis:** `OC: {kode}` (Other Cost) dan `OD: {kode}` (Other Discount)

**Siapa yang muncul di template?**

| Master | Masuk template jika… |
|--------|----------------------|
| Other Cost (`OC:`) | Status **Active** dan Applied Store = **All** atau mencakup toko yang dipilih |
| Other Discount (`OD:`) | **Aturan sama** — Active + Applied Store applicable |

| Tidak muncul | Alasan |
|--------------|--------|
| Master **Inactive** | Hanya active yang masuk template |
| Applied Store **kosong** | Tidak applicable ke settlement manapun |
| Applied Store **toko lain** | Hanya toko yang dipilih saat download |

**Contoh:** Other Cost hanya untuk Toko A → download template dengan Toko A terpilih → kolom `OC:` ada. Download dengan Toko B → kolom itu **tidak** ada.

Detail teknis & skenario QA: [requirement.md §4.6](./requirement.md).

**Nilai di file:** isi angka per kolom OC/OD. Nilai positif pada `OC:` = biaya tambahan; positif pada `OD:` = diskon (mengurangi total invoice).

### Membaca nilai Total Penghasilan di UI

Setelah upload sukses, klik angka **SI Success** → panel kanan menampilkan per invoice:

| Label | Arti |
|-------|------|
| **Net Sales SO** | Total order asli **sebelum PPN** |
| **Net Sales SI** | Total invoice yang di-generate. Setelah perbaikan yang sedang berjalan, tampil **sebelum PPN** (saat ini masih sesudah PPN) |
| **Difference SO-SI** | Selisih total order dan total invoice, keduanya sebelum PPN. **0 berarti invoice cocok dengan order.** Saat ini angkanya masih bisa selisih sebesar PPN untuk invoice yang sebenarnya sama dengan order — perbaikan sudah terdaftar |
| **Settlement Total** | Angka **Total Penghasilan dari file CSV** |
| **Difference Settlement-SI** | Selisih file vs total invoice **sesudah PPN** — gunakan untuk rekonsiliasi. Angkanya bukan selisih dari kolom Net Sales SI |

**Contoh:** order bernilai 9.000 sebelum PPN (9.900 sesudah PPN), invoice-nya 9.000 → Net Sales SO 9.000, Net Sales SI 9.000, Difference SO-SI 0.

Sistem **tidak** memblokir upload jika ada selisih kecil; operator yang mengecek kolom Difference.

---

## FAQ format file

**Q: File Shopee saya format lama (Income) — masih bisa upload?**  
A: **Tidak.** Hanya format **Penghasilan** (header di baris 3, kolom `Lihat berdasarkan`, baris Order saja). Export ulang dari Seller Centre → simpan CSV. Sample: [Template Settlement Shopee](https://docs.google.com/spreadsheets/d/1kgz3P6ucScl4Uxr6iiZOa8bbV2d0OdooZU4JTD5qmaw/edit?usp=sharing).

**Q: Baris “Produk” di file Penghasilan ikut di-settle?**  
A: **Tidak.** Hanya baris dengan `Lihat berdasarkan` = **Order**.

**Q: Booking Shopee (Order ID masih `-`) bisa di-settle?**
A: **Belum.** Settlement toko marketplace mencocokkan **Platform Order ID**. Tunggu booking status **MATCHED** → ID terisi di baris Sales Platform → baru upload. Approve booking amount 0 juga **tidak** langsung buat invoice. Pola: booking masuk dulu by Booking Number; Order ID sering nempel belakangan (lihat Sales Platform KB § Booking).

**Q: Bisa upload Excel?**  
A: Di layar ini upload **CSV**. Template Excel bisa diunduh sebagai referensi kolom, lalu simpan sebagai CSV.

**Q: Kenapa kolom OC/OD di template beda-beda per toko?**  
A: Kolom di-generate dari master Other Cost/Discount yang **Applied Store**-nya mencakup toko yang Anda pilih. Lihat §5 Others.

**Q: Other Cost inactive masih ada di template?**  
A: **Tidak.** Hanya master **Active** yang masuk template General.

**Q: Kenapa harus CSV bukan Excel?**  
A: Order ID marketplace (terutama TikTok) angkanya panjang; Excel mengubah format jadi scientific notation sehingga sistem tidak menemukan order.
