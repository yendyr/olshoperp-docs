---
doc_type: knowledge-base
menu: accounting-adjustment-inbound
menu_name: "Stock Addition Approval"
version: 1.3
last_updated: 2026-12-28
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

### Harga di Stock Addition Approval

Supaya tim Accounting bisa langsung melihat nilai barang yang ditambahkan tanpa membuka tiap baris.

- Di layar detail ada total harga di bagian bawah, dan tiap baris menampilkan **Unit Price** (harga per satuan sesuai satuan transaksi, mis. per Kilo Gram).
- Di daftar dokumen ada kolom **Total Price** yang bisa diurutkan dan difilter.
- **Export All** hanya mengeluarkan kolom yang sedang tampil di layar.
- Harga hanya tampil di menu Approval (Accounting), tidak di menu Stock Addition milik Supply Chain.

## Aturan FIFO baru (TO-BE)

**Belum dirilis.** Tanggal transaksi Stock Addition menentukan urutan keluar stok nantinya, jadi pastikan tanggalnya benar. Sistem tetap mengutamakan satu rak yang cukup, lalu mengambil stok dengan **Purchase Inbound Date** paling lama. Kalau tanggal itu kosong, dipakai tanggal masuk gudang. Penjelasan: [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 3. Troubleshooting Cepat

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| Kolom Store tidak bisa diedit | Dokumen sudah Approved/Rejected atau merupakan turunan Stock Opname | Jika turunan Stock Opname yang belum Approved, ubah di **Stock Opname Approval**. Jika sudah Approved, buat jurnal pembalik manual |
| Penyesuaian tidak muncul di Profit & Loss per Store | Store dikosongkan saat Approve | Cek di Profit & Loss dengan filter **Tanpa Store**, atau buat jurnal penyesuaian manual jika perlu dipindahkan ke Store tertentu |
