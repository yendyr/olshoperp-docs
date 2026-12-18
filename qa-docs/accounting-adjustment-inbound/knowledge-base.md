---
doc_type: knowledge-base
menu: accounting-adjustment-inbound
menu_name: "Stock Addition Approval"
version: 1.1
last_updated: 2026-12-18
owner: QA - Yemima
status: review
audience: operator
aliases: [Stock Addition Approval, approval penambahan stok, adjustment inbound]
---

# Stock Addition Approval — Knowledge Base

> **Audience:** Finance / Accounting · **Route:** `/accounting/adjustment-inbound`

---

## 1. Apa itu?

**Stock Addition Approval** adalah menu Finance untuk memeriksa harga/nilai dan menyetujui (**Approve**) dokumen penambahan stok yang diajukan tim gudang, sebelum stok dan jurnal persediaan resmi tercatat.

---

## 2. Alur Kerja Standar

```mermaid
flowchart TD
    A[Gudang buat Stock Addition] --> B[Finance buka Stock Addition Approval]
    B --> C{Perlu catat ke Store?}
    C -->|Ya| D[Pilih 1 Store di form Approval]
    C -->|Tidak| E[Kosongkan Store]
    D --> F[Klik Approve]
    E --> F
    F --> G[Stok bertambah dan Journal terbit]
```

**Keterangan langkah:**
- Pilihan **Store** (TO-BE) bersifat opsional dan hanya bisa diisi **1 Store** saja.
- Jika dokumen berasal dari **Stock Opname**, pilihan Store otomatis mengikuti dokumen Stock Opname induknya dan **terkunci** (tidak bisa diubah di menu ini).
- Kamu boleh memilih atau mengubah Store sebelum **Approve**, dan pilihan Store langsung tersimpan walaupun kamu langsung klik **Approve** tanpa klik **Save All** dulu.
- Setelah berstatus **Approved**, pilihan Store terkunci. Jika salah pilih Store setelah Approve, koreksi dilakukan melalui jurnal pembalik manual di menu **Journal**.

---

## 3. Troubleshooting Cepat

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| Kolom Store tidak bisa diedit | Dokumen sudah Approved/Rejected atau merupakan turunan Stock Opname | Jika turunan Stock Opname yang belum Approved, ubah di **Stock Opname Approval**. Jika sudah Approved, buat jurnal pembalik manual |
| Penyesuaian tidak muncul di Profit & Loss per Store | Store dikosongkan saat Approve | Cek di Profit & Loss dengan filter **Tanpa Store**, atau buat jurnal penyesuaian manual jika perlu dipindahkan ke Store tertentu |
