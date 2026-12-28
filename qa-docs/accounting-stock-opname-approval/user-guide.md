---
doc_type: user-guide
menu: accounting-stock-opname-approval
menu_name: "Stock Opname Approval"
version: 1.1
last_updated: 2026-12-28
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.2
owner: QA - Yemima
status: review
---

# Stock Opname Approval — Panduan Pengguna

**Siapa yang baca panduan ini:** tim Finance / Accounting  
**Menu di sistem:** Accounting → Stock Opname Approval

---

## 1. Apa Itu & Kenapa Penting

Stock Opname Approval adalah tempat Finance **meninjau selisih hasil hitung fisik gudang** dan menyetujui dokumen Stock Opname.

Begitu disetujui, sistem otomatis memproses dokumen penambahan dan pengurangan stok yang timbul dari selisih itu, berikut jurnal penyesuaiannya.

---

## 2. Overview Flow & Proses Bisnis

### Rantai proses

```mermaid
flowchart LR
    OPN[Stock Opname oleh gudang] --> FA[Stock Opname Approval]
    FA --> APP[Approve]
    APP --> ADD[Stock Addition turunan]
    APP --> DED[Stock Deduction turunan]
    ADD --> J1[Jurnal penambahan]
    DED --> J2[Jurnal pengurangan]
```

**Versi teks (tanpa diagram):**

1. Tim gudang menghitung fisik barang dan membuat dokumen **Stock Opname**.
2. Finance membuka dokumen itu di **Stock Opname Approval** dan meninjau selisihnya.
3. Finance klik **Approve**.
4. Sistem membuat dokumen **Stock Addition** untuk barang yang lebih, dan **Stock Deduction** untuk barang yang kurang.
5. Jurnal penyesuaian persediaan terbit dari kedua dokumen itu.

### Status dokumen

| Status | Artinya | Bisa diubah? |
|--------|---------|--------------|
| **Belum disetujui** | Masih bisa ditinjau dan diubah Store-nya | Ya |
| **Approved** | Sudah disetujui; turunan dan jurnal terbit | Tidak |
| **Rejected** | Ditolak | Tidak |

---

## 3. Sebelum Mulai (Flow Sebelum)

- Pastikan tim gudang sudah membuat dokumen Stock Opname.
- Kalau selisihnya perlu dibebankan ke toko tertentu, siapkan nama **Store**-nya.
- Kalau dalam satu gudang selisihnya milik beberapa toko berbeda, minta gudang membuat **dokumen Stock Opname terpisah per toko**.

---

## 4. Setelah Selesai (Flow Sesudah)

- Dokumen Stock Addition dan Stock Deduction turunan terbentuk dan **memakai Store yang sama** dengan Stock Opname-nya. Di menu Stock Addition Approval dan Stock Deduction Approval, Store itu terkunci.
- Jurnalnya tercatat atas Store tersebut dan muncul di **General Ledger** serta **Profit & Loss** per Store. Kalau Store kosong, masuk kelompok **Tanpa Store**.
- Setelah Approved, Store terkunci. Kalau salah, koreksi lewat jurnal pembalik manual di menu **Journal**.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 5. Yang Perlu Diperhatikan

- **Kalau kamu memilih Store,** hanya boleh **satu** Store per dokumen, dan boleh dikosongkan.
- **Kalau kamu mengganti Store lalu langsung klik Approve** tanpa Save All, Store yang baru tetap tersimpan dan diteruskan ke semua dokumen turunannya.
- **Kalau dokumennya Opening Stock atau Stock Remapping,** tidak ada pilihan Store. Opening Stock memengaruhi saldo awal, bukan laba rugi toko.
- **Kalau satu dokumen menghasilkan penambahan dan pengurangan sekaligus,** keduanya otomatis memakai Store yang sama. Store tidak bisa dipisah di dalam satu dokumen.
- **Pilihan Store hanya ada di menu Finance ini,** tidak di menu Stock Opname milik gudang.
- **Pilihan Store adalah fitur baru yang sedang disiapkan.** Kalau belum muncul di layarmu, berarti belum dirilis di server itu.
- **(TO-BE)** Nilai kerugian persediaan mengikuti harga modal stok yang dipilih sistem. Lihat [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **Accounting → Stock Opname Approval**.
2. Buka dokumen Stock Opname yang mau ditinjau.
3. Cek selisih hitung fisiknya.
4. Pilih **Store** di bagian atas dokumen bila selisih ini milik toko tertentu, atau biarkan kosong.
5. Klik **Approve**.
6. Kalau perlu, cek dokumen turunannya di **Stock Addition Approval** dan **Stock Deduction Approval**.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Kenapa penambahan dan pengurangan dari satu opname masuk ke Store yang sama?** Memang begitu aturannya: Store di dokumen Stock Opname diturunkan ke semua turunannya. Untuk memisah ke beberapa toko, buat Stock Opname terpisah per toko, atau reklas manual di Journal.
- **Opening Stock tidak punya pilihan Store?** Normal, tidak perlu diisi.
- **Store di Stock Addition/Deduction Approval terkunci?** Karena dokumen itu turunan Stock Opname. Ubah Store-nya di menu ini selama dokumen Stock Opname belum Approved.

---

## 8. Referensi

- [requirement.md](./requirement.md) — aturan lengkap dan kriteria penerimaan
- [knowledge-base.md](./knowledge-base.md) — panduan operator dan troubleshooting
- [technical.md](./technical.md) — detail untuk developer
- Menu terkait: [Stock Opname](../supplychain-stock-opname/), [Stock Addition Approval](../accounting-adjustment-inbound/), [Stock Deduction Approval](../accounting-adjustment-outbound/)
