---
doc_type: user-guide
menu: supplychain-mutation-transfer-void
menu_name: "Void Transfer"
version: 1.1
last_updated: 2026-12-28
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.3
owner: QA - Yemima
status: review
---

# Void Transfer — Panduan Pengguna

**Siapa yang baca panduan ini:** tim gudang yang mengembalikan barang dari order yang dibatalkan  
**Menu di sistem:** SCM → Transfer → Void

---

## 1. Apa Itu & Kenapa Penting

Menu Void berisi dokumen **pengembalian barang dari order yang dibatalkan (void)** ke rak gudang. Kode dokumennya diawali **TFV**.

Saat order dibatalkan setelah barangnya keluar rak, barang itu ditampung dulu di area **Voided Order**. Dokumen TFV dipakai untuk mengembalikannya ke lokasi rak, supaya stoknya bisa dijual lagi.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    A[Order dibatalkan] --> B{Barang sudah keluar rak?}
    B -->|Belum, masih di Wave| C[Stok langsung dilepas - tidak ada TFV]
    B -->|Sudah| D[Barang ditampung di Voided Order]
    D --> E[Sistem membuat TFV tanpa lokasi tujuan]
    E --> F[Kamu pilih lokasi dan Approve]
    F --> G[Stok kembali ke rak]
```

**Versi teks (tanpa diagram):**

1. Order dibatalkan.
2. Kalau barang belum keluar rak (masih di tahap Wave), stoknya langsung dilepas. Tidak ada dokumen TFV.
3. Kalau barang sudah di-pick, check, pack, atau ship, barang dipindah otomatis ke area Voided Order.
4. Sistem membuat dokumen TFV dengan lokasi tujuan masih kosong.
5. Kamu memilih lokasi rak tujuan, lalu menyetujui dokumen.
6. Stok kembali ke rak dan bisa dijual lagi.

### Status dokumen

| Status | Artinya |
|--------|---------|
| **Open** | Menunggu lokasi tujuan dan persetujuan |
| **Approved** | Barang sudah kembali ke lokasi tujuan |
| **Rejected** | Ditolak, barang tetap di Voided Order |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Tentukan lokasi rak tempat barang akan dikembalikan.
- Pastikan lokasi itu aktif di Warehouse Structure.

---

## 4. Setelah Selesai (Flow Sesudah)

- Stok kembali di lokasi tujuan dan bisa dipakai untuk order lain.
- Perpindahan bisa dicek di Real Time Stock dan Stock History.

---

## 5. Yang Perlu Diperhatikan

- **Tidak ada tombol Create.** Semua dokumen dibuat sistem.
- **Yang bisa kamu ubah hanya Location Destination.** Field lain terkunci.
- **Baris produk tidak bisa dihapus atau di-import.**
- **Dokumen tidak bisa disetujui sebelum Location Destination diisi.**
- **Pilihan lokasi hanya lokasi fisik yang aktif** dalam gudang yang sama.
- **Dokumen yang sudah Approved tidak bisa dihapus atau dibatalkan.**
- **(TO-BE)** Barang yang dikembalikan lewat Void Transfer tetap membawa tanggal pembelian awalnya. Lihat [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Transfer → Void**.
2. Saring kolom **Trx. Status** ke **Open**.
3. Buka dokumen. Cek **Trx. Ref** (order asal) dan produknya.
4. Pilih lokasi di **Location Destination**, lalu klik **Save**.
5. Klik **Approve**.

🎬 *Demo: [placeholder — rekaman layar mengisi lokasi dan menyetujui dokumen Void]*

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Muncul "The warehouse destination field is required."?** Lokasi tujuan belum diisi. Pilih lokasi, simpan, lalu setujui lagi.
- **Order sudah dibatalkan tapi tidak ada dokumen TFV?** Order dibatalkan saat masih di tahap Wave, jadi stok langsung dilepas.
- **Lokasi yang dicari tidak muncul?** Lokasinya tidak aktif atau berada di gudang lain.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Cancelled Order](../supplychain-cancelled-order/), [Broken](../supplychain-mutation-transfer-scrap/)
