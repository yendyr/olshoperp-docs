---
doc_type: knowledge-base-companion
menu: accounting-settlement-upload
menu_name: "Instant Settlement"
parent: knowledge-base.md
version: 2.7
last_updated: 2026-12-23
owner: QA - Yemima
status: review
audience: operator
---

# Instant Settlement — Tampilan, Tombol & Relasi Menu

Bagian dari [knowledge-base.md](./knowledge-base.md) v2.7. Berisi §7–§10 dan FAQ Delete/Approve/Reject. Isi dipindah utuh tanpa perubahan (23 Des 2026) supaya KB utama di bawah batas 250 baris.

---

## 7. Membaca Tampilan Tabel

| Kolom / Area | Arti |
|--------------|------|
| **Trx. Code & Date** | Kode `ST-xxx` + badge status import |
| **Store Name & File Name** | Toko + nama file; klik nama file untuk unduh ulang |
| **Sales Order** | SO File / Success / Failed |
| **Sales Invoice** | Generated, Failed, Approved, Journal (+ varian Failed) |
| **Outbound** | Sama struktur dengan SI |
| **Account Receive** | AR + jurnal AR (setelah approve) |
| **Progress Status** | 5 tahap upload |
| **Progress** | 4 tahap approve |
| **Imported By** | User yang upload |
| **Action** | Approve ✓ / Delete 🗑 |

**Tooltip:** arahkan ke setiap label (SO Success, SI Journal, dll.) untuk penjelasan singkat.

---

## 8. Tombol Header & Fungsinya

| Tombol | Fungsi |
|--------|--------|
| **Import → Import** | Upload file CSV untuk store terpilih |
| **Import → Download Template → CSV / Excel** | Unduh template contoh per platform |
| **Export** | Export daftar settlement (semua / halaman aktif) ke Excel |
| **Log Data** | Riwayat audit perubahan data settlement |
| **Refresh** | Muat ulang tabel |
| **Show Deleted** | Tampilkan settlement yang sudah dihapus |

---

## 9. Tombol Baris & Panel

| Aksi | Kapan dipakai |
|------|---------------|
| **Angka biru (klik)** | Buka panel detail: daftar order, invoice, outbound, AR, atau jurnal |
| **Angka merah (klik)** | Buka log error; jika ada ikon retry, klik untuk jalankan ulang job |
| **⚠️ di progress bar** | Proses macet >10 menit — klik untuk retry |
| **Approve (✓)** | Muncul jika upload selesai & user punya hak approval; disabled jika semua SI sudah punya AR |
| **Delete (🗑)** | Hapus/revert settlement; **boleh** meski sudah Approve (AR dari Instant Settlement); **tidak boleh** jika ada SI dengan AR luar |
| **Bulk Delete** | Multi-select di atas tabel — hanya muncul jika **semua** baris terpilih eligible Delete |
| **ApprovalDialog Reject** | Tolak pelunasan AR batch — header settlement rejected, tanpa AR |
| **⚠️ di progress bar** | Proses macet — **klik ikon** untuk retry batch |
| **Log error (angka merah)** | Buka slideover kanan → lihat pesan; tombol **Retry** / **Continue** per baris |

### Retry — di mana tombolnya?

| Situasi | Lokasi tombol |
|---------|---------------|
| Proses macet >10 menit | Ikon **⚠️ kuning** di bar progress (kolom Progress Status / Progress) |
| Error generate/approve batch | Slideover **LogTable** — tombol retry di header |
| Error 1 order saja | Slideover LogTable — tombol **Continue** per baris (kolom Action) |

**Retry** batch dan **Continue** per baris tetap bisa setelah file asli terhapus (sekitar 24 jam sesudah selesai), karena sistem memakai data yang sudah tersimpan, bukan file itu. Kalau ada file lain yang sedang diproses, Retry ditolak dan pesannya meminta menunggu sampai selesai.

---

## 10. Relasi Menu (Ringkas)

Settlement tidak berdiri sendiri — butuh setup master dan fulfillment sebelum upload.

```mermaid
flowchart LR
    SM[Settlement Mapping] --> IS[Instant Settlement]
    ST[Store COA / Cash Bank] --> IS
    WH[SO Shipped WH 3PL] --> IS
    FS[Failed Ship] -.->|kurangi qty| IS
    IS --> SI[Sales Invoice]
    IS --> OB[Outbound]
    IS -->|Approve| AR[Account Receive]
```

| Sebelum upload | Cek di menu |
|----------------|-------------|
| Mapping kolom biaya platform | Settlement Mapping |
| COA pendapatan & cash/bank receiving store | Store Setting |
| Order sudah Shipped (WH 3PL) | Sales Order + rantai gudang |
| Qty failed ship sudah benar | Failed Ship |
| Rantai gudang selesai (Wave → DO → Shipped) | Waves, Picking, Delivery Order |
| COA produk & periode fiskal | Product COA Group, Fiscal Period |
| Shipper & SKU valid | General Company (Shipper), System Product |

Detail integrasi lengkap: [requirement.md §10](./requirement.md#10-relasi-menu--integrasi).

### Pesan saat proses bentrok dan baris bukan Order

- Kalau dua proses settlement bertabrakan, sistem mencoba ulang otomatis 3 kali. Kalau tetap gagal, muncul pesan "Race condition occured, the system has tried 3 times but still failed. Please try again later." Tunggu sebentar lalu ulangi.
- Baris di file yang tipenya bukan Order tidak lagi dilewati diam-diam. Sistem memberi peringatan per baris, contoh "Row 12: Row type is not order."

---

## FAQ Delete/Approve/Reject

**Q: Apakah delete mengembalikan status Wave/Pick/Pack?**  
A: **Tidak.** Hanya stok yang di-revert. Order tetap Shipped — bisa settle ulang langsung.

**Q: Sudah Approve Instant Settlement — masih bisa Delete?**  
A: **Ya**, kalau AR-nya dari Approve Instant Settlement itu sendiri (rantai murni). Sistem menghapus Outbound, SI, dan AR settlement bersama-sama.

**Q: Kapan Delete terkunci?**  
A: Kalau ada Sales Invoice di batch yang sudah dilunasi lewat **Customer Payment di luar** Instant Settlement. Reverse AR luar dulu.

**Q: Saya sudah buat AR manual sebagian invoice, apa yang terjadi saat Approve?**  
A: Sistem hanya generate AR untuk invoice yang **belum** punya AR (Smart AR). Catatan: SI yang sudah punya AR manual juga membuat batch **tidak eligible Delete** sampai AR luar di-reverse.

**Q: Kenapa Approve ditolak padahal semua order sudah valid?**  
A: Cek **tanggal transaksi Sales Invoice** di batch. Semua harus **hari yang sama**. Jam boleh beda (contoh 09:00 dan 18:30 di tanggal yang sama). Kalau ada SI tanggal lain, pecah batch / file per tanggal.

**Q: Tanggal AR setelah Approve diambil dari mana?**  
A: **Tanggal** = tanggal SI (semua sudah sama). **Jam** = jam SI paling akhir di batch itu.

**Q: Apa beda Reject vs Delete?**  
A: **Reject** = tidak jadi generate AR (dokumen upload tetap). **Delete** = hapus rantai dokumen hasil settlement (jika eligible — termasuk AR dari Approve IS).
