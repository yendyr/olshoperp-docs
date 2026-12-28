---
doc_type: knowledge-base
menu: accounting-stock-opname-approval
menu_name: "Stock Opname Approval"
version: 1.2
last_updated: 2026-12-28
owner: QA - Yemima
status: review
audience: operator
aliases: [Stock Opname Approval, approval stock opname]
---

# Stock Opname Approval — Knowledge Base

> **Audience:** Finance / Accounting · **Route:** `/accounting/stock-opname-approval`

---

## 1. Apa itu?

**Stock Opname Approval** adalah menu Finance untuk meninjau selisih hasil hitung fisik gudang dan menyetujui (**Approve**) dokumen Stock Opname, yang secara otomatis memproses dokumen penambahan/pengurangan stok dan jurnal penyesuaiannya.

---

## 2. Alur Kerja Standar

```mermaid
flowchart TD
    A[Gudang buat Stock Opname] --> B[Finance buka Stock Opname Approval]
    B --> C{Perlu catat ke Store?}
    C -->|Ya| D[Pilih 1 Store di header Opname]
    C -->|Tidak| E[Kosongkan Store]
    D --> F[Klik Approve]
    E --> F
    F --> G[Addition dan Deduction turunan ikut Store Opname]
```

**Keterangan langkah:**
- Pilihan **Store** (TO-BE) bersifat **opsional** dan hanya bisa dipilih **1 Store** per dokumen Stock Opname (tidak berlaku untuk *Opening Stock*).
- Jika kamu memilih/mengubah Store lalu langsung klik **Approve** tanpa klik **Save All**, Store tetap otomatis tersimpan.
- Karena 1 dokumen Stock Opname bisa menghasilkan penambahan stok dan pengurangan stok sekaligus, **keduanya akan otomatis memakai Store yang sama** dari header Stock Opname dan terkunci di menu Addition/Deduction Approval.
- Jika selisih dalam 1 gudang perlu dibebankan ke beberapa Store berbeda, buat dokumen Stock Opname terpisah per masing-masing Store.

## Aturan FIFO baru (TO-BE)

**Belum dirilis.** Nilai kerugian persediaan mengikuti harga modal stok yang dipilih sistem. Sistem tetap mengutamakan satu rak yang cukup, lalu mengambil stok dengan **Purchase Inbound Date** paling lama. Kalau tanggal itu kosong, dipakai tanggal masuk gudang. Penjelasan: [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 3. Troubleshooting Cepat

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| Penambahan dan pengurangan stok dari 1 opname masuk ke Store yang sama | Desain sistem mewariskan 1 Store header Stock Opname ke seluruh turunannya | Untuk memisahkan pembebanan ke beberapa Store, buat dokumen Stock Opname terpisah per Store atau lakukan reklas manual di **Journal** |
| Tidak ada pilihan Store pada Opening Stock | Opening Stock dikecualikan karena memengaruhi saldo awal, bukan laba rugi operasional Store | Normal — tidak perlu diisi Store |
