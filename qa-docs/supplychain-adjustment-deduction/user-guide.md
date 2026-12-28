---
doc_type: user-guide
menu: supplychain-adjustment-deduction
menu_name: "Stock Deduction"
version: 1.1
last_updated: 2026-12-28
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.3
owner: QA - Yemima
status: review
---

# Stock Deduction — Panduan Pengguna

**Siapa yang baca panduan ini:** tim gudang yang mencatat pengurangan stok  
**Menu di sistem:** SCM → Stock Adjustment → Stock Deduction

---

## 1. Apa Itu & Kenapa Penting

Stock Deduction dipakai untuk **mengurangi stok tanpa penjualan**, misalnya barang hilang, selisih kurang, atau koreksi. Kode dokumennya **AO**.

Gudang menyusun dokumennya di menu ini. Finance yang menyetujui di **Stock Deduction Approval**. Setelah disetujui, stok berkurang dan jurnal penyesuaian tercatat.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    A[Gudang buat Stock Deduction] --> B[Tambah produk]
    B --> C[Status Open]
    C --> D[Finance approve di Stock Deduction Approval]
    D --> E[Stok berkurang dan jurnal terbit]
```

**Versi teks (tanpa diagram):**

1. Gudang membuat dokumen dan menambah produk yang dikurangi.
2. Dokumen diberi status Open.
3. Finance memeriksa dan menyetujui di Stock Deduction Approval.
4. Stok berkurang dan jurnal penyesuaian tercatat.

### Status dokumen

| Status | Artinya | Bisa diubah? |
|--------|---------|--------------|
| **Draft** | Masih disusun | Ya |
| **Open** | Siap diperiksa Finance | Ya |
| **Approved** | Stok sudah berkurang | Tidak |
| **Rejected** | Ditolak Finance | Tidak |

### Dokumen yang dibuat otomatis

Selain dibuat manual, dokumen AO juga muncul otomatis dari Stock Opname, Picking List, Transfer Inbound, Transfer External, Sales Return (untuk barang hilang), dan Stock Remapping.

---

## 3. Sebelum Mulai (Flow Sebelum)

- Siapkan daftar produk, lokasi, dan jumlah yang akan dikurangi.
- Pastikan produk itu tidak sedang dipakai di transaksi stok lain yang masih terbuka.
- Untuk import, pakai template dari sistem.

---

## 4. Setelah Selesai (Flow Sesudah)

- Setelah disetujui Finance, stok berkurang dan bisa dicek di Real Time Stock dan Stock History.
- Dokumen Approved tidak bisa diubah lagi.

---

## 5. Yang Perlu Diperhatikan

- **Tidak ada persetujuan di menu ini.** Persetujuan dilakukan Finance.
- **Maksimal 500 baris produk per dokumen.** Kalau lebih, pecah ke dokumen lain.
- **Tanggal tidak boleh lebih dari hari ini,** dan tidak boleh sebelum tanggal barang terakhir masuk ke lokasi itu.
- **Jumlah tidak boleh melebihi stok tersedia.** Produk bersatuan utuh harus diisi bilangan bulat.
- **Produk bundle, produk nonaktif, dan produk jasa tidak bisa dipakai.**
- **Gudang dan tanggal tidak bisa diganti** kalau sudah ada baris produk.
- **Dokumen otomatis punya batasan.** Dokumen dari Stock Opname, Picking List, atau Transfer External tidak bisa dihapus dari sini. Dokumen dari Stock Remapping harus diubah lewat Stock Remapping.
- **Belum ada fitur cetak.**
- **(TO-BE)** Saat sistem memilih stok yang dikurangi, stok yang paling lama dibeli diambil duluan. Harga tetap tidak tampil di menu ini. Lihat [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Stock Adjustment → Stock Deduction**, klik **Create**.
2. Isi **Transaction Date**, **Building Origin**, dan **Description**. Lampirkan file kalau perlu. Klik **Save**.
3. Tambah produk dengan salah satu cara:
   - **Select Product**: pilih satu per satu.
   - **Available Products**: centang beberapa stok, lalu klik **Use**.
   - **Import**: unggah file Excel sesuai template.
4. Periksa jumlah di setiap baris. Pakai **Group View** untuk melihat per produk.
5. Ubah status ke **Open**.
6. Beri tahu Finance untuk menyetujui di **Stock Deduction Approval**.

🎬 *Demo: [placeholder — rekaman layar membuat Stock Deduction]*

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Muncul "Out quantity must be greater than 0 and less than current available stock"?** Jumlahnya melebihi stok tersedia.
- **Muncul "Please wait, other import is being process"?** Import sebelumnya belum selesai. Tunggu lalu coba lagi.
- **Import ditolak karena jumlah baris?** Dokumen sudah mendekati 500 baris. Pakai dokumen baru.
- **Muncul "Another process is currently modifying this document"?** Ada proses lain yang sedang mengubah dokumen. Coba lagi sesaat lagi.
- **Angka Availability di file export berbeda dengan di layar?** Masih dalam perbaikan. Pakai angka di layar.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Stock Deduction Approval](../accounting-adjustment-outbound/), [Stock Addition](../supplychain-adjustment-addition/)
