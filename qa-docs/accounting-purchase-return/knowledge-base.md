---
doc_type: knowledge-base
menu: accounting-purchase-return
menu_name: "Purchase Return"
version: 1.4
last_updated: 2026-12-23
owner: QA - Yemima
status: review
audience: operator
aliases: [Purchase Return, retur beli, retur pembelian, kembalikan barang ke supplier, Billed Unbilled]
---

# Purchase Return — Knowledge Base

## 1. Apa itu Purchase Return?

Menu untuk mencatat **barang yang dikembalikan ke supplier** setelah barang itu sudah diterima di gudang, misalnya karena rusak, cacat, atau tidak sesuai pesanan. Begitu disetujui, stok berkurang dan pencatatan keuangannya ikut menyesuaikan.

Kode dokumen diawali `PT-`.

## 2. Kapan dipakai?

| Situasi | Pilih Type |
|---------|-----------|
| Supplier **belum** mengirim tagihan untuk barang itu (belum ada Purchase Invoice) | **Unbilled** |
| Supplier **sudah** menagih (Purchase Invoice sudah disetujui) | **Billed** |

Bedanya ada di catatan keuangan. Unbilled langsung membuat jurnal. Billed membuat **Debit Note** (nota potongan tagihan ke supplier) yang nanti dipakai saat membayar supplier.

## 3. Alur kerja standar

Barang yang mau diretur harus dikumpulkan dulu di **gudang retur pembelian** yang ditentukan di Warehouse Setting.

```mermaid
flowchart TD
    A[Pindahkan barang ke gudang retur] --> B[Create Purchase Return]
    B --> C[Isi tanggal, supplier, pilih Unbilled atau Billed]
    C --> D[Pilih barang di Available Product]
    D --> E[Ubah status ke Open]
    E --> F{Approve atau Reject}
    F -->|Approve Unbilled| G[Stok keluar dan jurnal terbit]
    F -->|Approve Billed| H[Stok keluar dan Debit Note terbentuk]
    F -->|Reject| I[Dokumen Rejected, stok masih tertahan]
```

**Keterangan langkah:**

- **Pindahkan barang ke gudang retur:** pakai Transfer Internal ke gudang yang diset sebagai lokasi retur pembelian. Barang di gudang lain tidak akan muncul.
- **Isi header:** tanggal tidak boleh lewat dari hari ini. Begitu ada barang di detail, supplier, type, dan tanggal terkunci. Kalau salah, hapus dulu semua barangnya.
- **Pilih barang:** klik **Use** per baris, atau centang beberapa lalu **Bulk Use** (sistem ambil stok paling lama dulu). Bisa juga ketik SKU langsung di baris kosong.
- **Saat barang dipilih,** stoknya langsung "dipesan" sehingga tidak bisa dipakai transaksi lain.
- **Approve** hanya bisa dari status Open. Kalau masih Draft, ubah dulu ke Open.
- **Billed:** setelah approve, buka kolom **Generated Trx** untuk melihat Debit Note-nya, lalu minta Finance approve Debit Note di menu Debit Note.

## 4. Memilih barang (Available Product)

- **Unbilled:** yang muncul adalah barang dari penerimaan barang supplier tersebut yang belum ditagih dan belum diretur habis. Kolom **Unbilled Return Status** menunjukkan qty yang sedang diproses retur (Prepared) dan yang sudah disetujui (Processed).
- **Billed:** yang muncul adalah baris dari Purchase Invoice supplier itu. Nomor referensinya nomor invoice (PI), bukan nomor PO. Kolom **Billed Return Status** artinya sama.
- **Availability** = stok yang masih bisa diambil di gudang retur.

## 5. Harga dan total retur

- **Unit Price (Before VAT):** harga satuan setelah diskon, belum termasuk VAT, sesuai satuan yang dipilih.
- **Total Price Return:** nilai retur per baris setelah diskon dan sudah termasuk VAT.
- Tabel detail punya tombol **Export** sendiri. Kalau detailnya kosong, muncul pesan "There is no data to export."
- Di bawah tabel detail ada blok **Totals**: Total Products, Disc Products, Total VAT, dan Total Price Return.
- Kolom Total Price Return juga ada di daftar dokumen dan ikut di Export All.
- Sebagian fitur export dan Totals masih diperbaiki Dev (card dibuka ulang).

## 6. Status dokumen

| Status | Artinya | Bisa diubah? |
|--------|---------|--------------|
| Draft | Masih disusun | Ya |
| Open | Siap disetujui | Ya |
| Rejected | Ditolak | Ya, bisa dikembalikan ke Draft/Open |
| Approved | Sudah disetujui, stok sudah keluar | Tidak, dan tidak bisa dihapus |

## 7. Troubleshooting

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| Muncul "Please set warehouse for purchase return in Warehouse Setting." | Lokasi gudang retur pembelian belum diatur | Minta admin mengisi Purchase Return Location di Warehouse Setting |
| Barang tidak muncul di Available Product | Barang belum dipindah ke gudang retur, stok habis, tanggal penerimaan lebih baru dari tanggal retur, atau (Billed) belum ada invoice disetujui | Cek satu per satu; pindahkan barang ke gudang retur bila perlu |
| "Return quantity exceeded …" | Qty retur melebihi sisa yang boleh diretur | Kurangi qty sesuai sisa di kolom status |
| "Approval failed, switch the transaction status to 'open' for approval." | Dokumen masih Draft | Ubah status ke Open lalu approve |
| Approve ditolak minta mengatur "Deposit of Purchase Return COA" | Akun deposit retur belum diisi di data supplier. Saat ini berlaku juga untuk retur Unbilled | Minta Finance mengisi akun itu di data supplier |
| Approve Unbilled minta mengatur akun Unbilled Goods / Inventory | Akun produk belum lengkap | Lengkapi pengaturan akun produk tersebut |
| Supplier/Type/tanggal tidak bisa diubah | Dokumen sudah punya barang di detail | Hapus semua baris detail dulu, baru ubah |
| Sudah Reject tapi stok tetap tidak bisa dipakai | Reject tidak melepas stok yang dipesan | Hapus baris detail atau dokumennya |
| Setelah approve Billed tidak ada jurnal | Jurnalnya ada di Debit Note, terbit saat Debit Note di-approve | Approve Debit Note di menu Debit Note |

## 8. FAQ

**Tooltip Billed menulis jurnalnya ke hutang (Accounts Payable). Benarkah?** Tidak lagi. Sekarang retur Billed membuat Debit Note, dan akun yang dipakai adalah Deposit of Purchase Return. Perbaikan teks tooltip sudah dicatat.

**Satu retur Billed berisi barang dari dua invoice, Debit Note-nya berapa?** Dua, satu per invoice.

**Supplier tampil nama atau kode?** Nama supplier tetap tampil.

**Apakah retur mengurangi qty yang bisa ditagih di Purchase Invoice?** Ya. Barang yang sedang atau sudah diretur tidak bisa ditagih lagi.

## Related Documents

[requirement.md](./requirement.md) · [technical.md](./technical.md) · [Debit Note](../accounting-debit-note/knowledge-base.md) · [Account Payment](../accounting-supplier-payment/knowledge-base.md)
