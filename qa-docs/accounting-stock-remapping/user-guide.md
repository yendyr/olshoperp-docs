---
doc_type: user-guide
menu: accounting-stock-remapping
menu_name: "Stock Remapping"
version: 1.5
last_updated: 2026-12-28
owner: QA - Yemima
status: review
source_docs:
  - ./requirement.md
  - ./knowledge-base.md
  - ./technical.md
source_version: 2.5
---

# Panduan Pengguna — Stock Remapping

**Siapa yang baca:** tim Finance / Accounting  
**Menu:** Finance Accounting → Stock Remapping  
**Route:** `/accounting/stock-remapping`

---

## 1. Apa Itu & Kenapa Penting

**Stock Remapping** mengubah identitas stok dari satu SKU ke SKU lain dalam satu transaksi. Sistem mengurangi stok asal dan menambah stok tujuan saat kamu approve — termasuk nilai harganya.

Menu ini ada di Finance Accounting karena menampilkan **harga satuan**, yang tidak untuk operator gudang biasa.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    A[Pilih batch stok Origin] --> B[Pilih SKU tujuan seinduk]
    B --> C[Isi qty satuan dasar]
    C --> D[Approve]
    D --> E[Stok pindah identitas]
```

**Versi teks:**

1. Buat transaksi Remapping.  
2. Pilih **batch stok (Stock ID)** yang mau diubah identitasnya.  
3. Pilih SKU tujuan dari **variant induk yang sama**.  
4. Isi jumlah dalam **satuan dasar**; simpan.  
5. Boleh ulang langkah 2–4; SKU tujuan yang sama boleh dipakai di baris lain.  
6. Approve — sistem memproses pengurangan lalu penambahan stok.

### Status

| Status | Arti |
|--------|------|
| Open | Masih bisa diedit |
| Approved | Sudah diproses; tidak diedit |
| Cancelled | Dibatalkan |

---

## 3. Sebelum Mulai

- Gudang origin aktif dan punya stok.  
- SKU Origin & tujuan: variant aktif, bukan SKU acak, COA Purchased/Manufactured.  
- SKU tujuan harus **satu induk** dengan Origin.  
- Pastikan satuan di master product Origin & tujuan masuk akal (satu Unit Class).

🎬 [Interactive demo akan ditambahkan di sini]

---

## 4. Setelah Selesai

- Stok Origin (batch yang dipilih) berkurang.  
- Stok SKU tujuan bertambah dengan harga mengikuti batch asal.  
- Dokumen pengurangan/penambahan stok muncul otomatis.

---

## 5. Yang Perlu Diperhatikan

- Pilih **batch (Stock ID)**, bukan sekadar “total SKU di gudang”.  
- Qty selalu dalam **satuan dasar** (kolom Avl. Base Unit = batas).  
- SKU tujuan **boleh sama** di beberapa baris (misalnya dua batch beda → satu SKU hasil).  
- Tidak bisa remap ke Single / BOM / Bundle di luar variant seinduk.  
- Import: isi SKU Origin, Remapped To, Qty — **tanpa Unit**; sistem memecah otomatis jika qty melebihi satu batch *(hanya tersedia di versi Finance Accounting; versi Supply Chain/SCM tetap input manual per Stock ID sesuai keputusan C-Level 2026-12-28)*.  
- Jika approve ditolak karena Unit Class: perbaiki master product dulu.
- Kalau kamu menambah atau mengubah SKU Origin (Select Product, Available Products, tambah manual, atau ganti SKU di baris) sementara SKU itu masih ada di Stock Addition, Stock Deduction, atau Stock Remapping lain yang belum selesai di lokasi yang sama, sistem menolak dan baris tidak tersimpan.
- Pengurangan atau penambahan stok yang otomatis dari baris remapping ini sendiri tidak menghalangi.
- **Tanggal transaksi** tidak boleh lebih awal dari saat batch itu masuk ke gudang (misalnya lewat transfer). Kalau lebih awal, batch ditolak — saat tambah baris maupun saat Approve.
- **(TO-BE)** Saat **Import Excel**, sistem memecah qty mulai dari stok yang paling lama dibeli. Lihat [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 6. Langkah-Langkah

1. Buka **Stock Remapping** → Create.  
2. Isi gudang & tanggal → simpan header.  
3. Available Product → pilih Stock ID → set Remapped To & Qty → simpan baris.  
4. Ulangi bila perlu.  
5. Approve.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **"Remapped To tidak muncul."** Bukan variant seinduk / tidak eligible.  
- **"Harga berubah-ubah dulu."** Perilaku lama (rata-rata); setelah update harus ikut batch yang dipilih.  
- **"Import tanpa Unit."** Memang — qty = satuan dasar.
- **"SKU ditolak, lokasi sudah dipakai."** Misalnya SKU `ABC-001` masih di Stock Deduction yang belum selesai, di gudang yang sama. Selesaikan atau hapus dari transaksi itu dulu. Pesannya bisa `ABC-001 — is used in an open Stock Deduction. Please finalize or remove it from that transaction to proceed..`
- **"Batch ditolak padahal stoknya ada."** Batch itu baru masuk ke gudang setelah tanggal transaksi. Contoh: transfer masuk 1 Agustus jam 15.03, remapping bertanggal 1 Agustus 00.00 → ditolak; bertanggal 2 Agustus → boleh. Pesannya `Stock inbound date is after outbound date`.

---

## 8. Referensi

| Sumber | Untuk apa |
|--------|-----------|
| [Knowledge Base](./knowledge-base.md) | Troubleshooting |
| [Requirement](./requirement.md) | Aturan & AC |
| [Technical](./technical.md) | Developer |
