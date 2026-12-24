---
doc_type: knowledge-base
menu: bulk-update-sales-order
menu_name: "Bulk Update Sales Order"
version: 1.4
last_updated: 2026-12-24
owner: QA - Yemima
status: draft
aliases: [BUSO, bulk update, ganti SKU massal, stop auto approve, process bulk]
---

# Bulk Update Sales Order — Knowledge Base

Menu untuk **mengubah banyak Sales Order sekaligus**: ganti System SKU, ubah qty/harga, atau tambah SKU baru — tanpa buka order satu per satu. Hasil akhirnya dicek di **All Sales Order**.

> Menu ini **sudah bisa dipakai**. Yang masih menunggu: memindahkan order **Draft** ke Open langsung dari menu ini, dan jam default **Trx. Date To** menjadi 23:59:59.

---

## 1. Apa itu & kapan dipakai

Pakai menu ini kalau stok warna/SKU habis, promo follow-up, atau perlu tambah hadiah ke banyak order yang masih bisa diubah.

**Jangan** pakai untuk membuat order baru dari Excel (itu **Import Processed / Non-Processed** di Sales Order / All Sales Order).

---

## 2. Alur kerja standar

```mermaid
flowchart TD
  A[Buat dokumen Bulk Update] --> B[Isi alasan perubahan]
  B --> C{Cara isi daftar?}
  C -->|Filter| D[Filter order + pilih SKU + Show Detail Lines]
  C -->|Import Excel| E[Upload file Detail Lines]
  D --> F[Stop Auto Approve]
  E --> F
  F --> G[Unapprove order Approved jika perlu]
  G --> H[Ganti SKU / qty / harga atau Add SKU]
  H --> I[Save All lalu Process Bulk]
  I --> J[Lihat Process Log]
  J --> M{Ada order Draft?}
  M -->|Ya| N[Ubah order ke Open]
  N --> K[Approve All Orders]
  M -->|Tidak| K
  K --> L[Cek hasil di All Sales Order]
```

**Keterangan langkah:**

- **Stop Auto Approve** wajib sebelum edit. Sekali di-stop, sistem tidak approve otomatis lagi — kamu yang approve manual.
- Order **Approved** yang belum ke wave & belum invoice: Unapprove dulu (langsung jalan, tidak bisa dibatalkan).
- Status dokumen harus **Open** saat Process Bulk. Kalau masih Draft, ubah ke Open dulu. Selama berjalan, dokumen menampilkan `Processing...`.
- **Process Bulk** baru benar-benar menulis perubahan ke order. Yang gagal ada alasannya di Process Log; yang sukses tidak otomatis “undo”.
- **Approve All Orders** (setujui semua order di dokumen ini) muncul di halaman utama setelah Process Bulk selesai, menggantikan tombol Process Bulk. Ini langkah terpisah: Process Bulk mengubah isi order, Approve All Orders menyetujui order-nya.
- Setelah di-approve, status order di daftar langsung berubah. Approve dari All Sales Order juga ikut terlihat di sini.
- Maksimal sekitar **500 baris** per dokumen.

> **Order Draft tidak bisa langsung di-approve.** Order harus Open dulu. Saat ini ubah statusnya ke Open di halaman Sales Order, lalu klik Approve All Orders lagi. Order General yang di-Unapprove dari menu ini juga kembali ke Draft.
>
> **Segera hadir:** saat Process Bulk kamu bisa memilih memindahkan order Draft ke Open, dan ada tombol **Set Draft to Open** di halaman utama. Setelah itu, Approve All Orders hanya memproses order Open.

---

## 3. Yang boleh & tidak boleh diubah

| Boleh | Tidak boleh |
|-------|-------------|
| Ganti System SKU (baris tetap sama; SKU marketplace tetap terlihat) | Hapus baris order lewat menu ini |
| Ubah qty & unit price (termasuk order marketplace) | Mengubah order yang sudah ke Default Waves / sudah invoice |
| Tambah SKU baru ke order | Menyalakan lagi auto-approve dari menu ini |

**Ganti SKU:** harga mengikuti harga lama kecuali kamu ubah. Pajak mengikuti pengaturan produk baru + aturan toko/perusahaan.

**Tambah SKU di order marketplace:** baris baru tidak terikat produk marketplace (aman dari sync menimpa).

---

## 4. Filter vs Import

Dua cara mengisi daftar baris:

1. **Filter** (status, toko, tanggal, nomor order, pilih SKU) lalu **Show Detail Lines**.
2. **Import** file Excel (Download Template / Upload / riwayat import).

**Jam di filter tanggal:** Trx. Date From otomatis mulai jam 00:00:00. Trx. Date To saat ini mengikuti jam dokumen, dan nantinya otomatis 23:59:59. Kamu tetap bisa mengganti jamnya.

Keduanya **mengganti seluruh** daftar. Kalau daftar sudah terisi, sistem minta konfirmasi dulu.

Order yang auto-approve-nya sudah di-stop tetap berhenti. Order baru yang masuk dari import/filter ulang harus di-stop lagi sebelum diedit.

---

## 5. Troubleshooting

| Gejala | Kemungkinan | Solusi |
|--------|-------------|--------|
| Tombol Process Bulk tidak aktif | Masih ada order di daftar yang belum Stop Auto Approve, atau dokumen masih Draft | Stop Auto Approve untuk semua order di daftar, lalu pastikan status Open |
| Order Approved tidak bisa diedit | Belum Unapprove | Centang → Unapprove (cek dulu belum wave/invoice) |
| Process Log Failed | Order sudah diubah orang lain / sudah approve / stok aturan / produk nonaktif | Baca pesan di log; perbaiki order, lalu klik **Re-process Failed** (proses ulang yang gagal saja) |
| Sebagian order tidak ikut tampil | Hasil filter lebih dari 600 order | Persempit filter, misalnya per toko atau per tanggal |
| Order hari ini tidak ikut tampil | Trx. Date order lebih baru daripada Trx. Date dokumen | Buat dokumen Bulk Update baru setelah order itu masuk |
| SKU tidak muncul di Select SKU | SKU tidak ada di order hasil filter | Perlonggar filter atau pastikan SKU memang ada di order itu |
| Import banyak baris gagal | Detail ID kosong padahal SKU sama di 2 baris; tanggal order setelah dokumen; qty 0 | Export Detail Lines dulu (Detail ID terisi), atau perbaiki Excel sesuai pesan Import Log |
| Setelah sukses, order belum Approved | Process Bulk hanya mengubah isi; approve order terpisah | Klik **Approve All Orders**, atau approve dari All Sales Order |
| Approve All Orders gagal: "This sales order is draft" | Status order masih Draft | Ubah order ke Open di Sales Order, lalu klik **Retry Failed** atau Approve All Orders lagi |

---

## 6. FAQ

**Apakah bisa batalkan Unapprove?**  
Tidak. Unapprove langsung mengubah status order.

**Di mana lihat jejak perubahan?**  
Audit Log di dokumen Bulk Update dan di halaman Sales Order (ada nomor dokumen BS- sebagai referensi).

**Kenapa cek hasil di All Sales Order?**  
Karena tujuan akhir operasional: order di daftar gabungan sudah menampilkan SKU/qty/harga baru setelah job selesai.

---

## Related

- [requirement.md](./requirement.md) — aturan lengkap & kartu Jira  
- [All Sales Order](../all-sales-order/knowledge-base.md) — pantau hasil
