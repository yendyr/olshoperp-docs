---
doc_type: knowledge-base
menu: supplychain-setting
menu_name: "Warehouse Setting"
version: 1.3
last_updated: 2026-12-23
owner: QA - Yemima
status: review
audience: operator
sections:
  core: [what-is, glossary, can-cannot, faq, help]
  modular: [data-source, how-to, troubleshooting]
---

# Warehouse Setting — Knowledge Base

> **Status v1.3 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira (ETM-8729, 8961, 9080, 9082, 11718, 14210, 14596, 15342, 18166). Banner DRAFT dicabut.

## 1. Apa itu Warehouse Setting?

Halaman untuk menentukan **lokasi khusus per Building**: ke mana barang dikeluarkan saat picking, ke mana barang rusak, retur, barang setengah jadi, barang jadi, dan barang gagal kirim disimpan. Sistem membaca setting ini otomatis di banyak proses gudang, jadi tidak perlu dipilih ulang di setiap transaksi.

**Lokasi menu:** SCM → Master Data → Warehouse Setting (`/supplychain/setting`, menu id 251).

## 2. Kolom Setting

| Kolom | Dipakai untuk |
|-------|---------------|
| **Building Code / Building Name** | Building aktif (gudang fisik level 19) — tidak bisa diubah di sini |
| **Out Rack Location** | Tujuan barang hasil picking (Picking List, Manual Picking List) |
| **Scrap Location** | Tujuan barang rusak — dokumen Broken / TFS |
| **Return Location** | Lokasi penampung barang retur penjualan (Sales Return) |
| **Purchase Return Location** | Lokasi penampung barang yang akan diretur ke supplier (Purchase Return, ETM-15342) |
| **WIP Location** | Lokasi barang setengah jadi di Assembly |
| **Finish Goods Location** | Lokasi barang jadi hasil Assembly |
| **Failed Ship Location** | Lokasi restock barang Failed Ship (ETM-11718) |

## 3. Yang Bisa / Tidak Bisa Dilakukan

### Bisa
- Mengisi atau mengganti tiap kolom langsung di tabel (inline); tiap kolom tersimpan sendiri.
- Memilih lokasi paling bawah (tanpa anak lokasi) di dalam Building yang sama.
- Melihat Audit Log perubahan.

### Tidak Bisa
- Menambah atau menghapus Building (dikelola di Warehouse Structure).
- Memilih lokasi yang masih punya anak lokasi.
- Mengosongkan kolom yang sudah terisi (hanya bisa diganti ke lokasi lain).
- Melihat Building milik company lain (ETM-18166).

## 4. Cara Pakai

1. Buka **SCM → Master Data → Warehouse Setting**.
2. Cari Building di tabel.
3. Klik kolom yang mau diisi, cari lokasi, pilih.
4. Perubahan tersimpan otomatis.
5. Cek riwayat lewat **Audit Log**.

## 5. Dampak ke Menu Lain

| Kalau kolom ini kosong | Akibatnya |
|------------------------|-----------|
| Out Rack | Picking List / Manual Picking List tidak bisa dibuat atau diselesaikan |
| Out Rack, Scrap, atau Return | Building tidak muncul sebagai pilihan gudang di Store Binding |
| Scrap | Transfer Inbound yang punya barang rusak tidak bisa di-approve |
| WIP atau Finish Goods | Assembly ditolak saat Open / Approve |
| Purchase Return (di semua Building) | Purchase Return menolak dengan pesan "Please set warehouse for purchase return in Warehouse Setting." |

Mengganti setting **tidak mengubah** dokumen yang sudah terbentuk.

## 6. Troubleshooting

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| "You can only select a warehouse without child locations." | Memilih lokasi yang masih punya anak | Pilih lokasi paling bawah |
| Building tidak muncul | Building nonaktif, virtual, atau milik company lain | Cek di Warehouse Structure |
| Lokasi baru belum muncul di pilihan | Lokasi belum aktif / di luar Building itu | Cek struktur lokasi di Warehouse Structure |
| Audit Log menampilkan angka, bukan nama gudang | Belum diperbaiki (ETM-9172, RE-OPEN) | Cocokkan ID ke Warehouse Structure |

## 7. FAQ

**Q: Apakah setting wajib diisi sebelum transaksi?**  
A: Ya untuk proses yang memakainya (lihat §5). Proses itu menolak dengan pesan bila lokasinya belum diisi.

**Q: Kenapa dokumen lama tetap ke lokasi lama setelah setting diganti?**  
A: Lokasi diambil saat dokumen dibuat, tidak dihitung ulang.

## 8. Butuh Bantuan?

Hubungi QA — Yemima atau tim SCM.

## Related Documents

| Doc | Path |
|-----|------|
| Requirement | [requirement.md](./requirement.md) |
| Technical | [technical.md](./technical.md) |
| User Guide | [user-guide.md](./user-guide.md) |
