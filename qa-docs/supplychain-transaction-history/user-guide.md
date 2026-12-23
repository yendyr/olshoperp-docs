---
doc_type: user-guide
menu: supplychain-transaction-history
menu_name: "BETA - Transaction History"
version: 1.0
last_updated: 2026-12-23
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.1
owner: QA - Yemima
status: review
---

# BETA - Transaction History — Panduan Pengguna

**Siapa yang baca panduan ini:** tim gudang, supervisor, dan auditor stok  
**Menu di sistem:** SCM → Report → BETA - Transaction History

---

## 1. Apa Itu & Kenapa Penting

Laporan ini menampilkan **semua pergerakan barang** (masuk, keluar, dan pindah lokasi) dalam satu daftar urut tanggal, per baris produk.

Gunanya untuk menelusuri apa saja yang terjadi di sebuah Building pada periode tertentu, tanpa membuka menu transaksi satu per satu.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    A[Pilih Building] --> B[Pilih periode maksimal 1 bulan]
    B --> C[Pilih tipe transaksi - opsional]
    C --> D[Apply]
    D --> E[Telusuri atau Export]
```

**Versi teks (tanpa diagram):**

1. Pilih satu atau beberapa Building.
2. Pilih periode, maksimal 1 bulan.
3. Kalau perlu, pilih tipe transaksi.
4. Klik Apply.
5. Telusuri daftar atau export ke Excel.

### Tipe transaksi yang bisa dipilih

Outbound External, Stock Addition, Stock Deduction, Picking List, Checking List, Packing List, Transfer Scrap, Transfer Void, Failed Ship, Transfer Collected, Sales Return, Purchase Return, Purchase Inbound, Other Inbound, Transfer Internal, Transfer External.

---

## 3. Sebelum Mulai (Flow Sebelum)

- Tentukan Building dan rentang tanggal yang ingin ditelusuri.

---

## 4. Setelah Selesai (Flow Sesudah)

- Klik **Trx. Code** untuk membuka dokumen transaksinya.
- Klik **Trx. Ref** untuk membuka dokumen asal, misalnya Sales Order atau Purchase Order.
- File export bisa diunduh dari daftar file export.

---

## 5. Yang Perlu Diperhatikan

- **Periode maksimal 1 bulan.** Lebih dari itu ditolak.
- **Kolom Description** menampilkan keterangan dari pembuat transaksi. Kalau transaksi dibuat sistem, keterangannya diambil dari dokumen asal.
- **Kolom Quantity tersembunyi** secara default. Tampilkan lewat pengaturan kolom.
- **Stock Opname tidak ada di pilihan tipe transaksi.**
- **Export maksimal 250.000 baris,** dipecah 5.000 baris per file, dan mengikuti filter yang aktif.
- **Menu ini masih BETA,** jadi tampilannya masih bisa berubah.

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Report → BETA - Transaction History**.
2. Pilih Building di **Filter Building**.
3. Pilih rentang tanggal di **Select Period**.
4. Kalau perlu, pilih tipe di **Filter Transaction Type**.
5. Klik **Apply**.
6. Untuk export, buka panel **Export All**, jalankan export, tunggu sampai selesai, lalu unduh filenya.

🎬 *Demo: [placeholder — rekaman layar memfilter dan export Transaction History]*

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Muncul "The maximum period is 1 month."?** Pecah periode menjadi beberapa bulan.
- **Muncul "Export is limited to 250,000 rows"?** Persempit Building, periode, atau tipe transaksi.
- **Muncul "There is no data to export"?** Filter tidak menghasilkan data. Longgarkan filter.
- **Trx. Ref berisi tanda strip?** Transaksi itu memang tidak punya dokumen asal.
- **Data lambat muncul?** Persempit periode dan Building.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Product Transaction History](../supplychain-product-transaction-history/)
