---
doc_type: knowledge-base
menu: omni-sales-platform
menu_name: "Dev - Sales Platform"
version: 1.25
last_updated: 2026-12-28
owner: QA - Yemima
status: review
audience: operator
aliases: [order terhapus, order deleted, soft delete, sales platform, order marketplace, sync shopee, failed process, booking shopee, Below Benchmark COGS, Auto Add VAT, Manual COGS, Benchmark COGS snapshot, Extract bundle, MATCHED, advance package, Pending Orders, Unmatched Bookings, TikTok price, ETM-16805, order dobel, duplicate order]
---

# Dev - Sales Platform — Knowledge Base

Halaman daftar order marketplace hasil sinkronisasi (Shopee, TikTok, Lazada, dll.). Order **tidak** dibuat manual di sini — tombol **Create** membuka Sales Order internal.

---

## 1. Apa itu & kapan dipakai

Pakai Sales Platform untuk:

- Memantau order yang sudah masuk dari toko online
- Melihat kenapa order gagal sync atau gagal proses (binding, stok, kurir, gudang)
- Melanjutkan approve → waves → packing → kirim
- Mengelola **Booking Shopee** (order cadangan tanpa nomor order buyer dulu)
- **(TO-BE)** Koreksi detail order **sebelum Approve**: tambah/ganti SKU, ubah qty/harga/disc/VAT — lihat §2b

---

## 2. Alur kerja standar

```mermaid
flowchart TD
    A[Marketplace] --> B[Sync otomatis / Bulk Sync]
    B --> C[Order muncul di Sales Platform]
    C --> D{Lolos cek?}
    D -->|Tidak| E[Failed Process / Failed Sync]
    D -->|Ya| F[Approve]
    F --> G[Waves & picking s/d kirim]
    G --> H[Selesai / Return jika ada masalah]
```

**Keterangan langkah:**

- **Sync** — sistem tarik order sesuai jadwal atau tombol Bulk Sync / Sync per baris.
- **Failed Sync** — order belum masuk sempurna; pakai Retry di pill **Order Failed Synchronize**.
- **Failed Process** — order sudah masuk tapi ada error (produk belum diikat, COA, stok, kurir, gudang).
- **Approve** — buka kunci proses gudang; bisa manual atau otomatis malam hari.
- **Return** — gabungan Sales Return dan/atau Failed Ship.

### 2b. Edit detail sebelum Approve (TO-BE)

Hanya status **Draft / Open**. Setelah **Approved**, detail terkunci.

| Boleh | Tidak boleh |
|-------|-------------|
| Tambah SKU (Select Product) / ganti product di baris | Hapus baris (tidak ada icon delete) |
| Ubah qty, unit price, disc, VAT | Edit setelah Approved |
| Extract Bundle (tetap boleh; bisa mengubah child) | Mengandalkan sync untuk mengembalikan nilai yang sudah Anda simpan |

Setelah perubahan **tersimpan**, sync marketplace **tidak** menimpa field itu lagi. Order yang sudah diedit harus **Approve manual**. Aturan lengkap: [requirement §6.8](./requirement.md).

---

## 3. Membaca daftar & pill

| Pill / panel | Kegunaan |
|--------------|----------|
| **Failed Process** | Tampilkan order bermasalah + ikon error; hover untuk pesan |
| **Order Failed Synchronize** | Order gagal ditarik dari marketplace; ada alasan & tombol Retry |
| **Ready to Process** | Order tanpa error flag |
| **Order Synchronize Status** | Hari ini: berapa order di platform vs sudah masuk sistem per toko |
| **Log Data** | Riwayat batch sync (sukses/gagal/dilewati per toko). **TO-BE:** tab **Pending Orders** (Order ID di-hold menunggu MATCHED) + pill **Unmatched Bookings** (booking tanpa Order ID) — ETM-15798 / [ASO §5.7](../all-sales-order/requirement.md) |

Ringkasan status di atas daftar (Sales Request → … → Complete / Return / Cancelled) saling eksklusif. Order **Rejected** saat ini tidak masuk ringkasan tersebut.

### Export All — judul file

**Export All** (**With Details** atau **Without Details**) meminta judul file dulu.

1. Klik **Export All** → **With Details** atau **Without Details**.
2. Dialog **Export File Name** terbuka. Field **File name** sudah terisi saran (boleh diganti, paling banyak 150 karakter). Contoh: `Dev - Sales Platform - With Details Export 05-11-2026_15.06.00`.
3. Klik **Export**. Kalau field kosong, muncul **File name is required.** dan file tidak dibuat.
4. Nama itu yang terunduh (file Excel, atau zip bila hasilnya dipecah) dan yang tampil di riwayat export. Kolom aksi mengikuti pilihan With/Without Details.
5. **Export Active Page Only** tidak membuka dialog.

Karakter yang tidak boleh di nama file diganti tanda minus. Contoh: `Laporan SO 05/11` tersimpan `Laporan SO 05-11`.

### Ikon proses gudang (Processing Status)

Urutan: Wave → Pick → Check → Pack → Collect → Ship.  
Abu = menunggu · Oranye = antre wave · Kuning = sedang dikerjakan · Hijau = selesai. Hover tiap ikon untuk teks status.

---

## 4. Booking Shopee

Order booking muncul dengan **Platform Order ID `-`** (kosong di sistem) dan **nilai sering 0**. Itu **bukan** berarti order belum masuk — biasanya sudah ada **Booking Number**; nomor order buyer baru terisi setelah status booking **MATCHED**.

| Boleh / tidak | Penjelasan |
|---------------|------------|
| Approve & proses gudang **manual** | Boleh (ETM-13108) — jangan tunggu Order ID dulu |
| Auto-approve malam hari | **Tidak** — booking dikecualikan |
| Get Resi / cetak label tanpa tracking | **Gagal** — sistem butuh tracking number untuk ship booking |
| Instant Settlement / unggah settlement | **Belum bisa** selama nomor order platform masih kosong — file settlement mencocokkan **No. Pesanan = Platform Order ID** |
| Approve booking = langsung buat invoice/jurnal revenue | **Tidak** — invoice marketplace datang lewat settlement setelah order match |
| Buat order kedua saat Order ID muncul sendiri (tanpa booking) | **Tidak boleh** — itu masih 1 pesanan; digabung saat **MATCHED** |

**Urutan yang benar:**

1. Booking masuk (Order ID `-`, amount 0, ada Booking Number) → boleh approve & siapkan gudang.
2. Pastikan **tracking / resi** tersedia agar ship booking tidak macet.
3. Tunggu status booking **MATCHED** → Platform Order ID terisi di **baris yang sama**, biasanya amount ikut order reguler.
4. Selesaikan shipped (WH 3PL) → baru **Instant Settlement**.

```mermaid
flowchart TD
    A[Shopee kirim Booking Number saja] --> B[1 SO di Sales Platform]
    B --> C[Ops proses gudang]
    B --> D[Order ID datang tanpa Booking Number]
    D --> E[Sistem tahan - jangan SO kedua]
    E --> F[Shopee MATCHED]
    F --> G[Order ID terisi di SO booking yang sama]
```

**Contoh nyata (mudah diingat):**

- **31 Agu malam** — masuk booking `260831AASC74GOWV7FM` (READY_TO_SHIP), belum ada Order ID → **1 baris** di sistem, ops bisa kerja.
- **2 Sep malam** — datang Order ID `2609031XP6RKDK` lewat jalur advance package **tanpa** nomor booking → sistem **tidak** bikin baris kedua.
- **3 Sep ~18:11** — booking status **MATCHED** → Order ID `2609031XP6RKDK` otomatis nempel ke baris booking itu; harga baru lengkap.

Kalau tidak ditahan sampai MATCHED, bisa muncul **2 order** dengan nomor yang sama (satu ada booking, satu tidak) — padahal hanya **1** pesanan dan hanya boleh diproses **1×** (masalah fatal yang sama pernah di UPFOS).

### Kalau 1 pesanan terlanjur jadi 2 order

Saat ini pengaman di atas hanya bekerja ketika order pertama kali masuk. Kalau tanda booking dari Shopee datang belakangan, order bisa telanjur tersimpan dua kali. Perbaikannya sudah terdaftar (ETM-18875).

**Yang perlu kamu lakukan sekarang:**

1. **Jangan proses keduanya.** Cari lewat Order ID, Booking Number, atau nomor resi yang sama.
2. Kalau salah satu sudah jalan di gudang, lanjutkan yang itu saja. Jangan kirim yang satunya ke wave.
3. Laporkan kedua kode order ke tim QA. Jangan hapus atau void sendiri.

**Setelah perbaikan live (TO-BE):**

| Kondisi dua order | Yang dilakukan sistem |
|-------------------|-----------------------|
| Keduanya belum diproses | Order booking dipertahankan, salinannya dihapus permanen |
| Salah satu sudah diproses | Yang sudah diproses dipertahankan |
| Keduanya sudah diproses | Tidak ada yang dihapus. Ditandai **Needs Review** untuk dicek manual |

Order yang belum pasti akan ditahan: tidak bisa di-approve dan tidak bisa masuk wave. Order Shopee baru dari toko yang masih punya booking belum match bisa tertahan sampai 60 menit. Alasannya terlihat di **Log Data → Pending Orders**.

**Contoh nyata:** 17 Des 2026, order `2612175DMF3RA3` masuk sebagai order biasa (SO-NLRTFQOT), padahal booking-nya sudah ada di SO-5VBCHZSF. SO-NLRTFQOT sudah diproses gudang, jadi itu yang dipertahankan.

Edit field booking (Other Information) dilakukan dari **All Sales Order**, bukan dari form list Sales Platform.

---

## 5. Sync & harga (yang perlu diketahui Ops)

- Toko harus **authorized** dan platform **Active**.
- Jadwal tarik order lebih jarang malam hari.
- **Order Sync Start Date** di Omni Setting membatasi order terlalu lama tidak ikut ditarik.
- **Harga Shopee (penting):** unit price di detail SO **bukan** sekadar harga “setelah diskon” di order detail API. Sistem memakai data **escrow** Shopee: harga diskon + **potongan yang ditanggung Shopee** (`shopee_discount`), supaya nilai penjualan seller tidak mengecil salah. Contoh: SKU tampil 25.900 di order detail padahal harga seller 53.999 karena Shopee menanggung 28.099.
- **Harga TikTok (TO-BE · ETM-16805):** unit price = **`original_price − seller_discount`** (seller_discount kosong → 0). Rumus lama `sale_price + platform_discount` (ETM-14808) overstate Penjualan Produk karena `platform_discount` API menggabungkan potongan item (sudah di `sale_price`) + potongan payment. **Hanya order sync setelah deploy** — order lama tidak di-recalculate.
- Jika harga line Shopee jadi **0** setelah sync, kemungkinan escrow gagal / item tidak ketemu — cek API Data Log (escrow) lalu **Sync** ulang; laporkan jika berulang.
- Order yang sudah masuk **sebelum** perbaikan harga escrow mungkin masih understated sampai di-sync/backfill ulang.
- Biaya/diskon tambahan dari label akun platform hanya info di SO — **tidak** ikut ke Sales Invoice.
- **PPN / Auto Add VAT (TO-BE):** setelah fitur live, apakah pajak produk otomatis terisi diikuti setting **Auto Add VAT (Platform Orders)** di **Store** toko itu (bukan setting customer di General Company). Atur di Store → Accounting & Tax. Detail: [Store KB](../omni-store-binding/knowledge-base.md).

---

### Order yang sudah dihapus tidak ikut berubah lagi

Order platform yang sudah dihapus **tidak lagi menerima perubahan dari marketplace**. Status, pembatalan, dan pengirimannya berhenti di kondisi saat dihapus. Sync juga tidak membuat order baru untuk Order ID yang sama.

- Tidak ada pesan error, dan order itu tidak muncul di **Failed Sync**.
- Jangan hapus order yang masih berjalan. Kalau pembeli membatalkan atau paketnya terkirim, kamu tidak akan melihatnya di OlshopERP.
- Kalau order terlanjur terhapus, cek status terbarunya di Seller Center, lalu laporkan ke tim QA.
- Untuk order dobel yang salinannya sudah dibersihkan, perubahan tetap masuk ke order yang dipertahankan.

**Contoh:** SO-FCFOB8ZQ dihapus saat statusnya masih menunggu pembatalan (IN_CANCEL). Statusnya tetap begitu sampai sekarang.

Berlaku untuk Shopee dan TikTok. Detail: [requirement §5.4.1](./requirement.md#541-order-yang-sudah-dihapus-soft-delete-tidak-menerima-perubahan-as-is).

### Void & recreate (TO-BE · ETM-15859)

| Aksi | Artinya |
|------|---------|
| **Void** | Batalkan. ID marketplace **tetap**. Sync **tidak** otomatis bikin SO baru. |
| **Void & Recreate** | Void + buat SO platform baru dari marketplace (ex **Void & Clone**). |
| **Recreate** | Di halaman **show** order yang sudah void — buat SO baru dari marketplace. |

**Order masih di antrian gudang (Wave) lalu di-Void (TO-BE · ETM-17109 / ETM-17110).** Berlaku order marketplace dan order internal. Kalau order masih di Wave dan belum diambil:

- Baris order itu di Wave hilang. Order lain yang masih aktif jangan ikut dihapus.
- Stok yang tadinya ditahan kembali bisa dijual, sebesar qty yang dilepas.
- Berlaku **Void** dan **Void & Recreate**, dari form, daftar, Checking List, maupun pembatalan otomatis karena marketplace membatalkan order yang sudah disetujui.
- Kalau barang sudah diambil, pembatalan setelah pengambilan tetap seperti biasa.

Contoh data: SKU WASHBEL40-blue ditahan 3 Pcs pada order yang sudah void. Setelah dibersihkan, ditahan habis dan 3 Pcs kembali tersedia. Contoh proses: ditahan 2, tersedia 8 → setelah **Void**, ditahan 0 dan tersedia 10.

Detail: [requirement §5.8](./requirement.md) · paritas [ASO §5.8](../all-sales-order/requirement.md).

## 6. Auto-approve

Sistem menjadwalkan approve massal tiap hari sekitar **19:00**. Order yang dicegah auto-approve antara lain: punya error flag, harga jual sebelum pajak (nilai primary) di bawah **Benchmark COGS**, booking, atau sudah ditandai cegah approve (misalnya setelah ganti produk). Pengaturan “menit delay” di Omni Setting saat ini **tidak** mengendalikan jadwal harian itu.

**Tanda Error Flag under COGS (TO-BE):** label **Below Benchmark COGS** — icon merah khusus di kolom Error Flag (dan di baris SKU yang under). Bisa difilter lewat advanced filter Error Flag. Manual approve tetap boleh. Detail: [Benchmark COGS KB](../accounting-product-benchmark-price/knowledge-base.md).

**Benchmark COGS di baris order (TO-BE):** nilai yang tersimpan = **COGS efektif** master saat line dibuat (Manual COGS jika override aktif, else rumus). Bukan selalu rumus mentah.
Kekurangan stok **tidak** menggagalkan approve otomatis; stok dicek terpisah setelahnya dan bisa muncul sebagai Failed Process.

---

## 7. Sales Return & Failed Ship

Kedua proses bisa membuat ringkasan **Return** di Sales Platform:

| Situasi | Menu yang dipakai |
|---------|-------------------|
| Barang gagal kirim / perlu dikembalikan dari alur kirim | **Failed Ship** |
| Retur/refund dari platform | **Sales Return** |

Pill di Failed Ship menonjolkan return platform yang **belum** outbound penuh. Daftar Sales Return platform boleh menampilkan order yang **sudah** outbound.

## Aturan FIFO baru (TO-BE)

**Belum dirilis.** Saat order marketplace diproses, sistem memakai stok yang paling lama dibeli. Sistem tetap mengutamakan satu rak yang cukup, lalu mengambil stok dengan **Purchase Inbound Date** paling lama. Kalau tanggal itu kosong, dipakai tanggal masuk gudang. Penjelasan: [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 8. Troubleshooting

| Gejala | Penyebab umum | Solusi |
|--------|---------------|--------|
| Order tidak muncul | Start Date / platform Inactive / toko unauthorized | Cek Omni Setting, Store Binding, Sync Status |
| Pill Failed Sync isi | Produk belum sync, line kosong, toko unauthorized | Perbaiki master → Retry |
| Ikon bind / COA / warehouse | Binding atau setting gudang kurang | Ikat produk / lengkapi COA / set WH Process |
| Harga Shopee terlalu kecil vs seller | Voucher/discount ditanggung Shopee tidak dijumlahkan (order lama / escrow miss) | Sync ulang order; cek escrow di API Data Log; eskalasi jika tetap understated |
| Status order tidak berubah padahal di marketplace sudah berubah | Order sudah dihapus di OlshopERP | Cek dengan **Show Deleted**. Order terhapus memang tidak ikut sync — lihat §5 *Order yang sudah dihapus tidak ikut berubah lagi* |
| Tidak auto-approve | Error flag, harga &lt; benchmark, booking | Perbaiki lalu approve manual atau tunggu retry error-approve |
| Booking: Get Resi gagal | Tracking number belum ada | Sync/ambil resi dulu; cek status booking di Shopee |
| Settlement: *Unable to find order* pada booking | Platform Order ID masih kosong (belum **MATCHED**) | Tunggu MATCHED → pastikan Order ID terisi di baris booking, baru upload settlement |
| Dua baris order dengan Order ID sama (satu ada booking) | Order ID sempat tersimpan terpisah sebelum MATCHED | Jangan proses keduanya, laporkan ke QA — lihat §4 *Kalau 1 pesanan terlanjur jadi 2 order* |
| Retry Failed Sync gagal terus dengan pesan *Duplicate entry* | Order ID itu sudah dipakai order lain (order dobel) | Jangan Retry berulang. Cari order dengan Order ID yang sama, lalu laporkan ke QA (ETM-18862) |
| **Extract** bundle gagal / *price must be greater than zero* | Price baris bundle masih **0** (booking belum punya harga) | Tunggu convert / harga terisi (> 0), lalu Extract lagi — [requirement §6.7](./requirement.md) |
| Detail order hilang / diganti ID setelah sync harga | Sync convert booking sempat **hapus+buat ulang** baris | **TO-BE:** sync hanya **edit harga** di baris yang sama (ETM-16212). Extract Bundle hanya sebelum masuk gudang |
| Pecahan harga bundle random aneh / berubah setelah wave | Proporsi sempat pakai Benchmark / rebuild dari random | **TO-BE:** pecah pakai **Retail Price** random; setelah wave pakai **SKU asli** yang sudah dipilih (ETM-16216) |
| Create membuka form lain | By design | Gunakan Sales Order internal untuk order manual |
| **Export All** tidak jalan / **File name is required.** | Field **File name** di dialog **Export File Name** masih kosong | Isi nama, lalu klik **Export** lagi |
| Setelah **Void**, stok masih ditahan atau order masih di Wave | Baris Wave milik order void masih hidup | Bersihkan hanya baris order yang di-void supaya stok kembali bisa dijual (ETM-17109 / ETM-17110). Jangan hapus order yang masih aktif. Contoh: WASHBEL40-blue ditahan 3 Pcs menjadi 0. Kalau sudah diambil, itu jalur void setelah picking |

---

## 9. FAQ

**Apakah bisa edit harga setelah Approved?** Tidak — form terkunci.  
**Apa beda Log Data dan API Data Log?** Log Data = batch sync toko; API Data Log = payload/detail di form order (mis. escrow Shopee).  
**Kenapa Net Sales beda dengan invoice?** Biaya/diskon tambahan di SP tidak masuk Sales Invoice.  
**Approve booking amount 0 apakah langsung jurnal 0?** Tidak. Settlement baru jalan setelah ada Platform Order ID (setelah **MATCHED**); biasanya amount sudah dari order yang sudah match.  
**Export All minta nama file?** Ya, untuk **With Details** dan **Without Details**. Kosongkan **File name** → **File name is required.** **Export Active Page Only** tidak menanyakan nama.  
**Void order yang masih di Wave?** Stok yang ditahan kembali bisa dijual, dan order keluar dari antrian Wave. Contoh: ditahan 2, tersedia 8 → setelah void ditahan 0, tersedia 10 (ETM-17110).  
**Boleh Extract bundle booking yang Price masih 0?** Tidak. Sistem menolak sampai Price > 0 (sering setelah MATCHED / harga platform masuk).
**Setelah order sudah pick/ship, sync harga boleh hapus baris detail?** Tidak. Sync hanya **ubah angka harga** di baris yang sama supaya dokumen gudang & Instant Settlement tidak putus (ETM-16212).
**Harga header bundle booking baru masuk setelah order sudah di gudang — pecahannya pakai apa?** Pakai **detail final** yang sudah ada (SKU asli setelah Send to Default Waves), bukan seolah masih random. Pecah harga berbasis **Retail Price** komponen (bukan Benchmark COGS) — ETM-16216.
**Kenapa Order ID sudah ada di Shopee tapi di OlshopERP masih `-` / belum nempel?** Sering Order ID datang dulu tanpa Booking Number. Sistem menahan create baris baru sampai webhook **MATCHED** menggabungkan keduanya — supaya tidak dobel. Contoh: booking `260831AASC74GOWV7FM` digabung ke `2609031XP6RKDK` baru saat MATCHED. **TO-BE:** pantau Order ID yang di-hold di **Log Data → Pending Orders**; booking tanpa Order ID lewat pill **Unmatched Bookings** (ETM-15798).

**Apa beda Log Data dan API Data Log?** Log Data = batch sync toko (+ TO-BE Pending Orders); API Data Log = payload/detail di form order (mis. escrow Shopee).

**Order yang sudah dihapus masih ikut berubah kalau ada perubahan dari marketplace?** Tidak. Datanya berhenti di kondisi saat dihapus, tanpa pesan error. Lihat §5.

**Order sudah dihapus (deleted) — boleh di-restore supaya sync masuk lagi?** Jangan anggap ini fitur siap pakai. Restore SO platform yang deleted **masih pending** (high risk: banyak relasi = banyak validasi; end user belum mau handle). Card: [ETM-13987](https://erpintegration.atlassian.net/browse/ETM-13987). Sync biasa **tidak** menghidupkan order yang sudah deleted.

---

## Related

- [Requirement](./requirement.md) · [Technical](./technical.md)
- [Failed Ship](../supplychain-failed-ship/knowledge-base.md) · [Sales Returns](../supplychain-sales-returns/knowledge-base.md)
- [Instant Settlement](../accounting-settlement-upload/knowledge-base.md)
