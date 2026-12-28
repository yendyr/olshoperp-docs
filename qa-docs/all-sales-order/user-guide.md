---
doc_type: user-guide
menu: all-sales-order
menu_name: "All Sales Order"
version: 1.12
last_updated: 2026-12-28
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.20
owner: QA - Yemima
status: review
---

# All Sales Order — Panduan Pengguna

**Siapa yang baca:** ops, busdev, finance ops, support  
**Menu:** Business Development → **All Sales Order**  
**Untuk apa:** Melihat **semua** pesanan (internal + marketplace) dalam satu layar

Detail import internal & Fulfillment Mode → [Dev - Sales Order](../sales-order-general/user-guide.md) · [Store](../omni-store-binding/user-guide.md).

---

## 1. Apa Itu & Kenapa Penting

All Sales Order menampilkan pesanan **general** dan **platform** bersama-sama untuk monitoring, Failed Process, Recheck, export, dan import internal (**Import Processed** / **Import Non-Processed**).

**(TO-BE)** Edit detail order **platform** (Draft/Open) dari ASO — tambah/ganti SKU, harga, disc, VAT — sama seperti Dev - Sales Platform. Setelah Approved, terkunci.

ASO tidak membuat aturan status baru — tiap baris mengikuti tipe SO-nya.

---

## 2. Overview Flow & Proses Bisnis

```mermaid
flowchart LR
    SP[Dev Sales Platform] --> ASO[All Sales Order]
    SOG[Dev Sales Order] --> ASO
    ASO --> MON[Monitor / Recheck / Import]
```

**Versi teks:**

1. Order masuk dari Dev - Sales Order atau Dev - Sales Platform.  
2. Keduanya tampil di All Sales Order.  
3. Ops memantau, Recheck, atau import internal dengan dua tombol yang sama seperti Dev - Sales Order.  
4. Proses gudang / tagihan tetap di menu hilir (kecuali jalur Non-Processed yang auto dari import).

🎬 [Interactive demo akan ditambahkan di sini]

### Siklus status

Mengikuti sumber: Draft → Open → Approved / Rejected / Void. ASO tidak menambah status.

**(TO-BE · ETM-15859)** Untuk order **platform**: **Void** membatalkan tanpa membuat order baru dari sync. Kalau perlu order marketplace hidup lagi, pakai **Recreate** (show, setelah void) atau **Void & Recreate**. Jangan mengandalkan sync terjadwal untuk “menghidupkan” order void.

**(TO-BE · ETM-17109)** Order yang sudah void saat masih di Wave tidak boleh masih menahan stok. Stok itu harus kembali bisa dijual. Jangan ikut melepas order lain yang masih aktif. Contoh: satu SKU reserved 3 Pcs pada order void kembali available setelah dibersihkan.

---

## 3. Sebelum Mulai (Flow Sebelum)

- [ ] Hak akses All Sales Order.  
- [ ] Import: atur **Fulfillment Mode** store (**Processed** / **Non Processed**).  
- [ ] Create manual: customer, store Others, produk siap.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 4. Setelah Selesai (Flow Sesudah)

- Approved terkunci sesuai tipe.  
- Recheck sukses → error flag diperbarui.  
- Import Non-Processed sukses → outbound + tagihan otomatis (lihat panduan Dev - Sales Order).

🎬 [Interactive demo akan ditambahkan di sini]

---

## 5. Yang Perlu Diperhatikan

- Create dari ASO = alur Sales Order General.  
- **Import Processed** vs **Import Non-Processed** harus cocok dengan Fulfillment Mode store.  
- Recheck hanya di All Sales Order, bukan list Dev - Sales Platform.  
- Template Excel import **tidak berubah**.  
- Di detail, tombol **Extract** pada SKU **bundle** hanya berhasil jika **Price** baris bundle **lebih dari 0**. Kalau masih 0 (sering di order booking), Extract ditolak sampai harga terisi.
- **(TO-BE)** Order ID Shopee yang menunggu match ke booking → cek **Log Data → Pending Orders**. Booking tanpa Order ID → pill **Unmatched Bookings**.
- Kalau kamu **Export All** (**With Details** atau **Without Details**) tanpa mengisi **File name**, sistem menolak dengan **File name is required.** **Export Active Page Only** tidak menanyakan nama.
- **Import Non-Processed:** satu baris gagal membuat seluruh SO itu tidak dibuat; SO lain di file tetap jalan.
- **(TO-BE)** Order di menu ini memakai stok yang paling lama dibeli saat diproses. Lihat [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 6. Langkah-Langkah (Step by Step)

### A. Monitoring

1. Buka All Sales Order → filter / pill Failed Process bila perlu.  
2. Buka detail sesuai tipe baris.

### A2. Log Data — Pending Orders (TO-BE)

1. Dari datalist, buka **Log Data**.  
2. Tab **Pending Orders** — lihat Order ID yang di-hold menunggu Shopee MATCHED ke booking.  
3. Pill **Unmatched Bookings** — list booking yang sudah masuk tapi Platform Order ID masih kosong.  
4. Setelah MATCHED, Order ID hilang dari Pending Orders (nempel ke baris booking).

### B. Import internal

1. Pastikan Fulfillment Mode store.  
2. Pilih **Import Processed** atau **Import Non-Processed**.  
3. Upload template yang sama → pantau history/progress/log.

### C. Create

1. **Create** → lengkapi seperti Dev - Sales Order → Open → Approve.

### D. Recheck

1. Jalankan **Recheck Failed Process** → cek ulang icon/error.
2. Icon **Unavailable Stock** dievaluasi memakai **Processing Order Date** di Unassign Wave (atau waktu sekarang jika tanggal kosong). **Last Checked** di tooltip seharusnya menampilkan tanggal evaluasi itu.

### E. Void / Recreate platform (TO-BE)

1. **Void** order platform → ID marketplace tetap; sync tidak auto-create.
2. Buka **show** order void → **Recreate** bila perlu SO baru dari marketplace.
3. Atau **Void & Recreate** (ex Void & Clone) untuk void + recreate sekaligus.
4. SO baru = tipe **platform**, bukan Sales Order General.
5. Kalau order masih mengantri di gudang dan belum diambil, **Void** atau **Void & Recreate** mengeluarkan order itu dari antrian dan mengembalikan stok yang ditahan. Jangan hapus baris milik order yang masih aktif. Contoh: ditahan 2, tersedia 8 → setelah void ditahan 0, tersedia 10.

### F. Export All

1. Klik **Export All** → **With Details** atau **Without Details**.
2. Di dialog **Export File Name**, isi atau ubah **File name**. Saran sudah terisi, misalnya `All Sales Order - With Details Export 05-11-2026_15.06.00` (paling banyak 150 karakter).
3. Klik **Export**. Kalau nama kosong, muncul **File name is required.**
4. File yang terunduh memakai nama itu (Excel, atau zip bila hasilnya dipecah beberapa bagian). Nama yang sama tampil di riwayat export.
5. **Export Active Page Only** tidak membuka dialog.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 7. Tips & Hal yang Sering Bikin Bingung

- ASO = jendela; aturan bisnis di menu sumber + Store.  
- Tombol import di ASO **identik** dengan Dev - Sales Order.  
- Platform Order ID di baris general ≠ nomor order marketplace.  
- Error Flag **Below Benchmark COGS** (harga sebelum pajak di bawah HPP acuan) berlaku di ASO sama seperti di Sales Platform / Dev Sales Order — filter lewat label Error Flag; auto-approve bisa ditahan, approve manual tetap boleh.
- **(TO-BE)** Setelah Void, sync **tidak** boleh bikin SO baru sendiri — pakai **Recreate** / **Void & Recreate** (ETM-15859).
- Kalau **Export** di dialog **Export File Name** ditolak, isi **File name** dulu. Contoh `Laporan SO 05/11` tersimpan `Laporan SO 05-11` karena garis miring tidak boleh di nama file.

---

## 8. Referensi

| Untuk | Dokumen |
|-------|---------|
| Aturan QA ASO | [requirement.md](./requirement.md) |
| Troubleshooting | [knowledge-base.md](./knowledge-base.md) |
| Teknis | [technical.md](./technical.md) |
| Dev - Sales Order | [../sales-order-general/user-guide.md](../sales-order-general/user-guide.md) |
| Store | [../omni-store-binding/user-guide.md](../omni-store-binding/user-guide.md) |
