---
doc_type: user-guide
menu: accounting-adjustment-inbound
menu_name: "Stock Addition Approval"
version: 1.1
last_updated: 2026-12-28
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.3
owner: QA - Yemima
status: review
---

# Stock Addition Approval — Panduan Pengguna

**Siapa yang baca panduan ini:** tim Finance / Accounting  
**Menu di sistem:** Accounting → Stock Addition Approval

---

## 1. Apa Itu & Kenapa Penting

Stock Addition Approval adalah tempat Finance **memeriksa nilai barang dan menyetujui** dokumen penambahan stok yang diajukan tim gudang.

Selama belum disetujui di sini, stok belum resmi bertambah dan jurnal persediaannya belum tercatat.

---

## 2. Overview Flow & Proses Bisnis

### Rantai proses

```mermaid
flowchart LR
    SCM[Stock Addition oleh gudang] --> FA[Stock Addition Approval]
    FA --> APP[Approve]
    APP --> STK[Stok gudang bertambah]
    APP --> JRN[Jurnal persediaan terbit]
    JRN --> PL[General Ledger dan Profit and Loss]
```

**Versi teks (tanpa diagram):**

1. Tim gudang membuat dokumen **Stock Addition**.
2. Finance membuka dokumen itu di **Stock Addition Approval**, mengecek harga dan nilainya.
3. Finance klik **Approve** (atau **Reject** bila ada yang salah).
4. Setelah Approve, stok gudang bertambah dan jurnal persediaan terbit otomatis.
5. Jurnal itu terbaca di **General Ledger** dan **Profit & Loss**.

### Status dokumen

| Status | Artinya | Bisa diubah di menu ini? |
|--------|---------|--------------------------|
| **Draft / Open** | Belum disetujui | Ya |
| **Approved** | Sudah disetujui; stok bertambah, jurnal terbit | Tidak |
| **Rejected** | Ditolak | Tidak |
| **Void** | Dibatalkan | Tidak |

Harga dan total tetap tampil di semua status.

---

## 3. Sebelum Mulai (Flow Sebelum)

- Pastikan tim gudang sudah membuat dokumen Stock Addition.
- Kalau penambahan ini perlu dicatat ke toko tertentu, siapkan nama **Store**-nya.
- Kalau dokumen berasal dari **Stock Opname**, Store-nya diatur di menu **Stock Opname Approval**, bukan di sini.

---

## 4. Setelah Selesai (Flow Sesudah)

- Stok gudang bertambah dan jurnal persediaan terbit otomatis.
- Kalau Store diisi, jurnalnya tercatat atas Store itu dan muncul di laporan **Profit & Loss** per Store.
- Kalau Store kosong, jurnalnya masuk kelompok **Tanpa Store** di Profit & Loss.
- Setelah Approved, Store tidak bisa diganti. Kalau ternyata salah, koreksi lewat jurnal pembalik manual di menu **Journal**.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 5. Yang Perlu Diperhatikan

- **Kalau kamu memilih Store,** hanya boleh **satu** Store per dokumen, dan boleh juga dikosongkan.
- **Kalau kamu mengganti Store lalu langsung klik Approve** tanpa Save All, Store yang baru tetap tersimpan.
- **Kalau dokumen berasal dari Stock Opname,** Store otomatis mengikuti dokumen Stock Opname-nya dan terkunci.
- **Kalau dokumennya Opening Stock atau Stock Remapping,** tidak ada pilihan Store.
- **Kalau dokumen sudah Approved atau Rejected,** Store terkunci.
- **Harga hanya tampil di menu Finance ini.** Menu Stock Addition milik tim gudang tidak menampilkan harga.
- **Pilihan Store adalah fitur baru yang sedang disiapkan.** Kalau belum muncul di layarmu, berarti belum dirilis di server itu.
- Pencatatan Store berlaku untuk dokumen sejak fitur itu dirilis; dokumen lama tidak diisi ulang.
- **(TO-BE)** Tanggal transaksi Stock Addition menentukan urutan keluar stok nantinya, jadi pastikan tanggalnya benar. Lihat [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **Accounting → Stock Addition Approval**.
2. Cari dokumen di daftar. Kolom **Total Price** bisa diurutkan dan difilter untuk membantu mencari.
3. Buka dokumennya. Cek tiap baris: **Unit Price** adalah harga per satuan yang dipakai di transaksi, dan total seluruh baris ada di bagian bawah tabel.
4. Kalau perlu, ubah qty, satuan, atau Unit Price. Total baris, total bawah, dan **Total Value** langsung ikut berubah tanpa reload.
5. Pilih **Store** bila penambahan ini milik toko tertentu, atau biarkan kosong.
6. Klik **Approve**. Atau klik **Reject** bila dokumen salah.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Contoh harga per satuan:** harga barang Rp10.000 per Pcs. Kamu menambah 2 Box, dan 1 Box isinya 12 Pcs. Maka Unit Price tampil **Rp120.000 per Box** dan Total Price **Rp240.000**.
- **Kolom Store tidak bisa diedit?** Dokumennya sudah Approved/Rejected, atau berasal dari Stock Opname. Untuk turunan Stock Opname yang belum Approved, ubah Store-nya di Stock Opname Approval.
- **Penyesuaian tidak muncul di Profit & Loss per Store?** Kemungkinan Store dikosongkan saat Approve. Cek dengan filter **Tanpa Store**, atau buat jurnal penyesuaian manual.
- **Export All** hanya mengeluarkan kolom yang sedang tampil di layar. Kalau kolom Total Price disembunyikan, kolom itu tidak ikut ter-export.

---

## 8. Referensi

- [requirement.md](./requirement.md) — aturan lengkap dan kriteria penerimaan
- [knowledge-base.md](./knowledge-base.md) — panduan operator dan troubleshooting
- [technical.md](./technical.md) — detail untuk developer
- Menu terkait: [Stock Addition](../supplychain-adjustment-addition/), [Stock Opname Approval](../accounting-stock-opname-approval/), [Stock Deduction Approval](../accounting-adjustment-outbound/)
