---
doc_type: user-guide
menu: accounting-adjustment-outbound
menu_name: "Stock Deduction Approval"
version: 1.1
last_updated: 2026-12-28
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.3
owner: QA - Yemima
status: review
---

# Stock Deduction Approval — Panduan Pengguna

**Siapa yang baca panduan ini:** tim Finance / Accounting  
**Menu di sistem:** Accounting → Stock Deduction Approval

---

## 1. Apa Itu & Kenapa Penting

Stock Deduction Approval adalah tempat Finance **memeriksa nilai dan menyetujui** dokumen pengurangan stok, misalnya karena barang hilang atau rusak di gudang.

Selama belum disetujui di sini, persediaan belum resmi berkurang dan jurnal kerugian atau penyesuaian persediaannya belum tercatat.

---

## 2. Overview Flow & Proses Bisnis

### Rantai proses

```mermaid
flowchart LR
    SRC[Manual, Stock Opname, atau alur Order] --> FA[Stock Deduction Approval]
    FA --> APP[Approve]
    APP --> JRN[Jurnal terbit]
    JRN --> PL[Profit and Loss per Store]
```

**Versi teks (tanpa diagram):**

1. Dokumen pengurangan stok masuk, dari salah satu sumber ini: dibuat manual oleh gudang, dari Manual Picking List, dari Stock Opname, atau otomatis dari alur order (Failed Ship, Sales Return, Picking List dari Sales Order).
2. Finance membuka dokumen di **Stock Deduction Approval** dan mengecek nilainya.
3. Finance klik **Approve** (atau **Reject**).
4. Setelah Approve, stok berkurang dan jurnal terbit otomatis.
5. Jurnal itu terbaca di **General Ledger** dan **Profit & Loss**.

### Status dokumen

| Status | Artinya | Bisa diubah di menu ini? |
|--------|---------|--------------------------|
| **Draft / Open** | Belum disetujui | Ya |
| **Approved** | Sudah disetujui; stok berkurang, jurnal terbit | Tidak |
| **Rejected** | Ditolak | Tidak |
| **Void** | Dibatalkan | Tidak |

Unit Price dan Total Price tampil di semua status.

---

## 3. Sebelum Mulai (Flow Sebelum)

- Pastikan dokumen Stock Deduction sudah ada (dibuat gudang atau terbentuk otomatis).
- Kalau pengurangan ini perlu dibebankan ke toko tertentu, siapkan nama **Store**-nya.
- Kalau dokumen berasal dari Stock Opname, Store-nya diatur di **Stock Opname Approval**.

---

## 4. Setelah Selesai (Flow Sesudah)

- Stok berkurang dan jurnal terbit otomatis.
- Kalau ada Store, jurnal tercatat atas Store itu dan muncul di **Profit & Loss** per Store. Kalau kosong, masuk kelompok **Tanpa Store**.
- Setelah Approved, Store terkunci. Kalau salah, koreksi lewat jurnal pembalik manual di menu **Journal**.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 5. Yang Perlu Diperhatikan

- **Kalau dokumen dibuat manual atau dari Manual Picking List tanpa Sales Order,** kamu boleh memilih **satu** Store, atau mengosongkannya.
- **Kalau dokumen berasal dari Stock Opname, Failed Ship, Sales Return, atau Picking List dari Sales Order,** Store sudah terisi otomatis dari dokumen asalnya dan terkunci.
- **Kalau dokumennya Stock Remapping,** tidak ada pilihan Store.
- **Kalau kamu mengganti Store lalu langsung klik Approve** tanpa Save All, Store yang baru tetap tersimpan.
- **Kalau dokumen sudah Approved atau Rejected,** Store terkunci.
- **Harga hanya tampil di menu Finance ini.** Menu Stock Deduction milik gudang tidak menampilkan atau mengekspor harga.
- **Tampilan Group View tidak menampilkan harga.** Pakai Detail View untuk melihat Unit Price dan Total Price.
- **Pilihan Store, kolom Unit Price, dan kolom Qty/Total Price di daftar masih dalam pengujian.** Kalau belum muncul di layarmu, berarti belum dirilis di server itu.
- Pencatatan Store berlaku untuk dokumen sejak fitur itu dirilis; dokumen lama tidak diisi ulang.
- **(TO-BE)** Unit Price, Total Price, dan jurnal kerugian mengikuti stok yang dipilih sistem. Lihat [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **Accounting → Stock Deduction Approval**.
2. Cari dokumen. Kolom **Qty** dan **Total Price** bisa diurutkan dan difilter angka, termasuk angka desimal.
3. Buka dokumennya dan pakai **Detail View**. Cek **Unit Price** tiap baris dan **Total Price** di bagian Basic Info.
4. Pilih **Store** bila dokumen ini manual dan milik toko tertentu, atau biarkan kosong.
5. Klik **Approve**, atau **Reject** bila dokumen salah.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Contoh harga per satuan:** harga lot barang Rp10.000 per Pcs. Kamu mengurangi 2 Box, 1 Box isinya 12 Pcs. Maka Unit Price tampil **Rp120.000 per Box** dan Total Price **Rp240.000**.
- **Contoh pemilihan Store:** barang hilang di gudang toko Ponti, dokumennya dibuat manual. Pilih Store Ponti sebelum Approve supaya kerugiannya muncul di Profit & Loss toko Ponti.
- **Store terkunci dan tidak bisa diganti?** Dokumennya dari Stock Opname atau alur order, atau sudah Approved. Untuk turunan Stock Opname yang belum Approved, ubah di Stock Opname Approval. Kalau sudah Approved, reklas lewat jurnal manual.
- **Kerugian stok tidak muncul di filter Store Profit & Loss?** Store kosong saat Approve. Cek filter **Tanpa Store**, atau reklas lewat jurnal manual.
- **Export All:** kolom Qty selalu ikut. Total Price ikut hanya kalau kolomnya sedang tampil. Unit Price hanya ada di export With Details.

---

## 8. Referensi

- [requirement.md](./requirement.md) — aturan lengkap dan kriteria penerimaan
- [knowledge-base.md](./knowledge-base.md) — panduan operator dan troubleshooting
- [technical.md](./technical.md) — detail untuk developer
- Menu terkait: [Stock Deduction](../supplychain-adjustment-deduction/), [Stock Opname Approval](../accounting-stock-opname-approval/), [Stock Addition Approval](../accounting-adjustment-inbound/)
