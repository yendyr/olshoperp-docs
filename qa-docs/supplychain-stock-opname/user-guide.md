---
doc_type: user-guide
menu: supplychain-stock-opname
menu_name: "Stock Opname"
version: 1.1
last_updated: 2026-12-28
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.4
owner: QA - Yemima
status: review
---

# Stock Opname — Panduan Pengguna

**Siapa yang baca panduan ini:** tim gudang yang melakukan hitung fisik stok  
**Menu di sistem:** SCM → Stock Opname

---

## 1. Apa Itu & Kenapa Penting

Stock Opname dipakai untuk **mencatat hasil hitung fisik stok** dan menyesuaikan selisihnya ke sistem. Kode dokumennya **SP**.

Gudang mengisi lokasi dan jumlah fisik di menu ini. Finance mengisi harga dan menyetujui di **Stock Opname Approval**. Setelah disetujui, stok di sistem sama dengan hasil hitung fisik.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    A[Gudang buat Stock Opname] --> B[Isi lokasi dan qty fisik]
    B --> C[Sistem hitung selisih]
    C --> D[Stock Addition untuk selisih lebih]
    C --> E[Stock Deduction untuk selisih kurang]
    D --> F[Finance isi harga dan approve]
    E --> F
    F --> G[Stok sistem sama dengan fisik]
```

**Versi teks (tanpa diagram):**

1. Gudang membuat dokumen dan mengisi lokasi serta jumlah fisik setiap produk.
2. Sistem menghitung selisih dengan stok di sistem.
3. Selisih lebih masuk ke satu dokumen Stock Addition, selisih kurang masuk ke satu dokumen Stock Deduction. Keduanya dibuat otomatis.
4. Finance mengisi harga satuan dan menyetujui di Stock Opname Approval.
5. Stok di sistem disesuaikan dengan hasil hitung fisik.

### Status dokumen

| Status | Artinya | Bisa diubah? |
|--------|---------|--------------|
| **Draft** | Masih disusun | Ya |
| **Open** | Siap diperiksa Finance | Ya |
| **Approved** | Selisih sudah masuk stok | Tidak |
| **Rejected** | Ditolak | Tidak |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Selesaikan hitung fisik per lokasi.
- Pastikan produk yang dihitung tidak sedang dipakai transaksi stok lain yang masih terbuka.
- Untuk import, pakai template terbaru dari sistem. Template ini tidak berisi kolom harga.

---

## 4. Setelah Selesai (Flow Sesudah)

- Setelah Finance menyetujui, stok berubah sesuai selisih dan bisa dicek di Real Time Stock dan Stock History.
- Label Colli bisa dicetak untuk baris yang punya selisih.

---

## 5. Yang Perlu Diperhatikan

- **Harga satuan tidak diisi di menu ini.** Kolom harga hanya ada di Stock Opname Approval milik Finance.
- **Jumlah fisik harus bilangan bulat.**
- **Lokasi harus berada di bawah Building Origin.**
- **SKU yang sama boleh dicatat di lokasi berbeda,** tetapi kombinasi SKU dan lokasi yang sama tidak boleh dobel. Itu berlaku di dokumen yang sama maupun di Stock Opname lain yang masih terbuka.
- **Maksimal 500 baris per dokumen,** termasuk baris pengurangan stok yang dibuat otomatis.
- **Produk jasa dan produk aset tidak bisa di-opname.**
- **Gudang dan tanggal tidak bisa diganti** kalau sudah ada baris.
- **Menghapus dokumen yang masih Open** juga menghapus Stock Addition dan Stock Deduction turunannya.
- **(TO-BE)** Kalau hasil hitung lebih sedikit dari stok sistem, stok yang paling lama dibeli dikurangi duluan. Lihat [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Stock Opname**, klik **Create**.
2. Periksa **Transaction Date**, **Building Origin**, dan **Description**. Field ini terisi otomatis dari transaksi terakhir dan bisa diubah. Klik **Save**.
3. Tambah produk dengan salah satu cara:
   - **Input manual**: pilih produk dan **Location**, lalu isi jumlah fisik.
   - **Available Warehouse**: centang stok yang mau dihitung, lalu klik **Use**.
   - **Import**: unggah file Excel sesuai template.
4. Periksa selisih di setiap baris.
5. Ubah status ke **Open**.
6. Beri tahu Finance untuk mengisi harga dan menyetujui di **Stock Opname Approval**.

🎬 *Demo: [placeholder — rekaman layar membuat Stock Opname]*

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Muncul "Location already in use for ... in another open stock opname"?** Lokasi dan SKU itu sedang dihitung di dokumen lain. Pilih lokasi lain, atau selesaikan dokumen itu dulu.
- **Muncul "The selected warehouse must be a descendant of the origin warehouse."?** Lokasi berada di luar Building Origin.
- **Muncul "No stock difference, no stock addition or deduction generated"?** Jumlah fisik sama dengan sistem. Ini normal.
- **Muncul "Please wait, other import is being process"?** Import sebelumnya belum selesai. Tunggu lalu coba lagi.
- **Kolom harga tidak ada?** Memang disembunyikan di menu gudang. Harga diisi Finance.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Stock Opname Approval](../accounting-stock-opname-approval/), [Stock Addition](../supplychain-adjustment-addition/), [Stock Deduction](../supplychain-adjustment-deduction/)
