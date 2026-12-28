---
doc_type: user-guide
menu: supplychain-mutation-transfer-scrap
menu_name: "Broken (Transfer Scrap)"
version: 1.1
last_updated: 2026-12-28
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.2
owner: QA - Yemima
status: review
---

# Broken (Transfer Scrap) — Panduan Pengguna

**Siapa yang baca panduan ini:** tim gudang / supervisor yang menyetujui perpindahan barang rusak  
**Menu di sistem:** SCM → Transfer → Broken

---

## 1. Apa Itu & Kenapa Penting

Menu Broken berisi dokumen **pemindahan barang rusak ke gudang Scrap**. Kode dokumennya diawali **TFS**.

Kamu tidak membuat dokumen ini sendiri. Sistem membuatnya otomatis setiap kali ada barang yang dicatat rusak (Broken) di proses lain. Dengan begitu, barang rusak tidak tercampur dengan stok yang bisa dijual.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    A[Barang dicatat rusak di proses lain] --> B[Sistem membuat dokumen TFS]
    B --> C{Disetujui otomatis?}
    C -->|Ya| D[Stok pindah ke gudang Scrap]
    C -->|Belum| E[Kamu cek dan klik Approve]
    E --> D
```

**Versi teks (tanpa diagram):**

1. Barang dicatat rusak di proses lain.
2. Sistem membuat dokumen TFS.
3. Sebagian dokumen langsung disetujui bersama dokumen asalnya; sisanya menunggu kamu setujui.
4. Setelah disetujui, stok barang rusak pindah ke gudang Scrap.

### Dari mana dokumen TFS muncul

| Proses asal | Dokumen TFS-nya |
|-------------|-----------------|
| **Failed Ship** dengan barang rusak | Disetujui otomatis bersama Failed Ship |
| **Sales Return** dengan barang rusak | Disetujui otomatis bersama Sales Return |
| **Checking List**, saat produk diganti | Disetujui otomatis saat Checking List disetujui |
| **Penerimaan Transfer External** dengan barang rusak | Menunggu persetujuanmu |
| **Transfer Inbound** dengan barang rusak | Menunggu persetujuanmu |

### Status dokumen

| Status | Artinya |
|--------|---------|
| **Open** | Menunggu disetujui |
| **Approved** | Stok sudah pindah ke gudang Scrap |
| **Rejected** | Ditolak, stok tidak pindah |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Setiap Building harus sudah punya **gudang Scrap**. Atur di **Warehouse Setting**, bagian Building Configuration Broken & Void.
- Tanpa gudang Scrap, Transfer Inbound yang punya barang rusak tidak bisa disetujui.

---

## 4. Setelah Selesai (Flow Sesudah)

- Stok barang rusak tercatat di gudang Scrap dan tidak lagi terhitung sebagai stok siap jual.
- Perpindahan ini bisa dicek di Real Time Stock dan Stock History.
- Menu ini tidak membuat jurnal akuntansi; dokumen hanya memindahkan stok.

---

## 5. Yang Perlu Diperhatikan

- **Tidak ada tombol Create.** Semua dokumen dibuat sistem.
- **Dokumen dari Failed Ship atau Transfer External hanya bisa disetujui,** tidak bisa diubah.
- **Dokumen yang asalnya gudang In Transit atau Pick juga tidak bisa diubah.**
- **Dokumen dari Transfer External tidak bisa dihapus.**
- **Dokumen yang sudah Approved tidak bisa dihapus atau dibatalkan.**
- **Kalau sistem sedang menghitung stok akhir** produk di dokumen itu, persetujuan ditolak sementara. Tunggu sebentar lalu coba lagi.
- **(TO-BE)** Barang rusak yang dipindah tetap membawa tanggal pembelian awalnya. Lihat [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **SCM → Transfer → Broken**.
2. Saring kolom **Trx. Status** ke **Open** untuk melihat dokumen yang menunggu.
3. Buka dokumen. Cek **Trx. Ref** (dokumen asal), produk, dan jumlahnya.
4. Klik **Approve**. Untuk banyak dokumen sekaligus, centang di daftar lalu pakai persetujuan massal.

🎬 *Demo: [placeholder — rekaman layar menyetujui dokumen Broken]*

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Muncul "A Scrap warehouse must be configured for the destination warehouse."?** Building belum punya gudang Scrap. Atur di Warehouse Setting.
- **Muncul "Approval is being processed"?** Dokumen sedang diproses. Muat ulang halaman.
- **Tombol Save tidak ada?** Dokumen itu memang hanya bisa disetujui.
- **Mau memindahkan barang rusak secara manual?** Pakai Transfer Internal biasa.

---

## 8. Referensi

- [requirement.md](./requirement.md) · [knowledge-base.md](./knowledge-base.md) · [technical.md](./technical.md)
- Menu terkait: [Warehouse Setting](../supplychain-setting/), [Void](../supplychain-mutation-transfer-void/)
