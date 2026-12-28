---
doc_type: knowledge-base
menu: accounting-adjustment-outbound
menu_name: "Stock Deduction Approval"
version: 1.3
last_updated: 2026-12-28
owner: QA - Yemima
status: review
audience: operator
aliases: [Stock Deduction Approval, approval pengurangan stok, adjustment outbound]
---

# Stock Deduction Approval — Knowledge Base

> **Audience:** Finance / Accounting · **Route:** `/accounting/adjustment-outbound`

---

## 1. Apa itu?

**Stock Deduction Approval** adalah menu Finance untuk memeriksa nilai HPP dan menyetujui (**Approve**) dokumen pengurangan stok (misalnya barang hilang atau rusak di gudang) sebelum persediaan berkurang dan jurnal kerugian/penyesuaian persediaan terbit.

---

## 2. Alur Kerja Standar

```mermaid
flowchart TD
    A[Dokumen Stock Deduction masuk] --> B{Asal dokumen?}
    B -->|Manual atau Manual Picking List| C[Pilih 1 Store opsional]
    B -->|Opname atau Order Failed Ship Return PL| D[Store otomatis terisi dan terkunci]
    C --> E[Klik Approve]
    D --> E
    E --> F[Stok berkurang dan Journal terbit]
```

**Keterangan langkah:**
- Untuk **Stock Deduction manual** (contoh: barang hilang di gudang toko Ponti), Finance dapat memilih **1 Store** (opsional) di menu ini.
- Kamu dapat langsung klik **Approve** setelah mengubah Store tanpa perlu klik **Save All** terlebih dahulu — pilihan Store tetap ikut tersimpan.
- Jika dokumen merupakan turunan otomatis dari **Stock Opname**, **Failed Ship**, **Sales Return**, atau **Picking List (dari Sales Order)**, Store sudah terisi otomatis mengikuti dokumen induk/order asalnya dan **terkunci**.
- Setelah berstatus **Approved**, pilihan Store terkunci. Jika salah pilih Store setelah Approve, koreksi dilakukan melalui jurnal pembalik manual di menu **Journal**.

### Harga di Stock Deduction Approval

Supaya tim Accounting bisa langsung melihat nilai barang yang dikurangi.

- Di layar detail, tiap baris menampilkan **Unit Price** (harga per satuan sesuai satuan transaksi) dan Basic Info menampilkan **Total Price**.
- Di daftar dokumen ada kolom **Qty** dan **Total Price** yang bisa diurutkan dan difilter angka.
- **Export All** ikut menampilkan kolom tersebut.
- Harga hanya tampil di menu Approval (Accounting), tidak di menu Stock Deduction milik Supply Chain.
- Fitur ini masih dalam pengujian QA.

## Aturan FIFO baru (TO-BE)

**Belum dirilis.** Unit Price, Total Price, dan jurnal kerugian mengikuti stok yang dipilih sistem. Sistem tetap mengutamakan satu rak yang cukup, lalu mengambil stok dengan **Purchase Inbound Date** paling lama. Kalau tanggal itu kosong, dipakai tanggal masuk gudang. Penjelasan: [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 3. Troubleshooting Cepat

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| Field Store terkunci tidak bisa diganti | Dokumen berasal dari Stock Opname atau alur Order (Failed Ship/Sales Return/Picking List SO), atau sudah Approved | Untuk turunan Stock Opname yang belum Approved, ubah di **Stock Opname Approval**. Jika sudah Approved, lakukan reklas lewat jurnal manual |
| Kerugian stok tidak muncul di filter Store Profit & Loss | Store kosong saat Approve | Cek di filter **Tanpa Store** pada Profit & Loss, atau reklas via jurnal manual ke Store terkait |
