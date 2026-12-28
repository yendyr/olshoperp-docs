---
doc_type: knowledge-base
menu: supplychain-adjustment-deduction
menu_name: "Stock Deduction"
version: 1.3
last_updated: 2026-12-28
owner: QA - Yemima
status: review
audience: operator
---

# Stock Deduction — Knowledge Base

> **Status v1.2 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira (ETM-15084, 15201, 15209, 16540, 17020, 17023, 17333, 17865, 17900, 18003, 18548). Banner DRAFT dicabut.

## 1. Apa itu Stock Deduction?

Dokumen untuk **mengurangi stok tanpa penjualan**, misalnya barang hilang, selisih kurang saat opname, atau koreksi. Kode dokumen **AO**.

Di menu SCM ini gudang **membuat dan menyusun** dokumennya. Persetujuan (approve) dilakukan Finance di menu **Stock Deduction Approval** (Accounting). Setelah disetujui, stok berkurang dan jurnal penyesuaian terbit.

**Lokasi menu:** SCM → Stock Adjustment → Stock Deduction (`/supplychain/adjustment-deduction`).

## 2. Asal Dokumen

| Asal | Keterangan |
|------|------------|
| Dibuat manual | Tombol Create di menu ini |
| Stock Opname | Selisih kurang saat opname di-approve |
| Picking List | Barang hilang (Lost) saat Complete; dipecah per Store asal Sales Order (ETM-18548) |
| Transfer Inbound / Transfer External | Barang hilang saat penerimaan |
| Sales Return | Barang retur yang hilang |
| Stock Remapping | SKU asal saat remapping di-approve (dikelola dari dokumen Stock Remapping) |

## 3. Status

| Status | Artinya | Bisa diubah? |
|--------|---------|--------------|
| **Draft** | Masih disusun | Ya |
| **Open** | Siap diajukan ke Finance | Ya |
| **Approved** | Stok sudah berkurang + jurnal terbit | Tidak |
| **Rejected** | Ditolak Finance | Tidak |

## 4. Yang Bisa / Tidak Bisa Dilakukan

### Bisa
- Membuat dokumen: Transaction Date, Building Origin, Description (maks. 150 karakter), lampiran.
- Menambah produk lewat **Select Product**, panel **Available Products** (centang lalu Use), atau **Import** Excel.
- Melihat detail dalam **Group View** per produk (ETM-15201).
- Mengubah Out Qty dan menghapus baris selama belum Approved.
- Export daftar (dengan atau tanpa detail), Audit Log, Approval Log.

### Tidak Bisa
- Approve dari menu ini — approve di **Stock Deduction Approval**.
- Lebih dari **500 baris** detail per dokumen, lewat jalur apa pun (ETM-17333).
- Tanggal transaksi lebih dari hari ini, atau sebelum tanggal barang terakhir masuk ke lokasi itu (ETM-17865).
- Memakai SKU yang sedang dipakai transaksi stok lain yang masih terbuka (ETM-17020, ETM-17023).
- Out Qty desimal untuk SKU bersatuan utuh, atau melebihi stok tersedia.
- Memakai produk bundle, produk nonaktif, produk Service, atau produk ber-COA Asset.
- Mengganti gudang atau tanggal bila detail sudah ada.
- Menghapus dokumen hasil Stock Opname, Picking List, atau Transfer External; mengubah dokumen hasil Stock Opname atau Stock Remapping.
- Mencetak (belum ada desain print).

## 5. Cara Pakai

1. Buka **SCM → Stock Adjustment → Stock Deduction** → **Create**.
2. Isi Transaction Date, Building Origin, Description → Save.
3. Tambah produk: Select Product, Available Products, atau Import.
4. Periksa Out Qty tiap baris.
5. Set status **Open** bila sudah siap.
6. Finance menyetujui di **Accounting → Stock Deduction Approval**.

## Aturan FIFO baru (TO-BE)

**Belum dirilis.** Saat sistem memilih stok yang dikurangi, stok yang paling lama dibeli diambil duluan. Harga tetap tidak tampil di menu ini. Sistem tetap mengutamakan satu rak yang cukup, lalu mengambil stok dengan **Purchase Inbound Date** paling lama. Kalau tanggal itu kosong, dipakai tanggal masuk gudang. Penjelasan: [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

## 6. Troubleshooting

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| "Out quantity must be greater than 0 and less than current available stock" | Qty melebihi stok tersedia | Kurangi qty atau cek stok |
| "...must be entered with a quantity in whole numbers not decimals." | SKU satuan utuh diisi desimal | Isi bilangan bulat |
| "...already has prepared detail data ... can't modify warehouse" | Detail sudah ada | Hapus detail dulu atau buat dokumen baru |
| "Please wait, other import is being process" | Import sebelumnya belum selesai | Tunggu, cek riwayat import |
| "The file contains ... rows, but this Stock Deduction only has ..." | Melewati sisa kapasitas 500 baris | Pecah ke dokumen lain |
| "You cannot delete this data because it auto generated from ..." | Dokumen otomatis | Kelola dari dokumen asal |
| "This document is automatically generated from Stock Remapping..." | Dokumen dari Stock Remapping | Ubah lewat Stock Remapping |
| "Another process is currently modifying this document..." | Dua proses mengubah dokumen bersamaan | Coba lagi sesaat lagi |

## 7. FAQ

**Q: Kenapa tidak ada tombol Approve?**  
A: Approve dilakukan Finance di Stock Deduction Approval, karena approve menerbitkan jurnal.

**Q: Availability di detail berbeda dengan file export?**  
A: Patokan: Availability dikurangi qty yang sedang dipotong (ETM-16540). Perbedaan di file Export with Details masih terbuka (ETM-16379, RE-OPEN).

**Q: Beda dengan Outbound External?**  
A: Outbound External untuk barang keluar ke pihak luar; Stock Deduction untuk penyesuaian persediaan dengan jurnal penyesuaian.

## Related Documents

| Doc | Path |
|-----|------|
| Requirement | [requirement.md](./requirement.md) |
| Technical | [technical.md](./technical.md) |
| User Guide | [user-guide.md](./user-guide.md) |
| Approval (Finance) | [../accounting-adjustment-outbound/](../accounting-adjustment-outbound/) |
