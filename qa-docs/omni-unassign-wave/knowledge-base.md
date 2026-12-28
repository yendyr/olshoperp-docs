---
doc_type: knowledge-base
menu: omni-unassign-wave
menu_name: "Unassign Wave"
version: 1.8
last_updated: 2026-12-28
owner: QA - Yemima
status: review
aliases: [unassign wave, send to default waves, default wave queue, send wave logs, failed process wave, processing order date, processing date, unavailable stock, last checked]
audience: operator
---

# Unassign Wave — Knowledge Base (Operator)

**Audience:** Warehouse Operation / Fulfillment, Support  
**Route:** `/omni/unassign-wave`

---

## 1. Apa itu Unassign Wave?

Unassign Wave adalah **antrian order yang sudah disetujui** tetapi belum dikirim ke proses gudang (Default Wave). Dari sini operator memilih order lalu klik **Send to Default Waves** supaya stok di-reserve dan order siap masuk picking.

Tanpa langkah ini, order tidak masuk rantai fulfillment gudang.

---

## 2. Kapan dipakai?

| ✅ Pakai Unassign Wave jika | ❌ Jangan harapkan order muncul jika |
|-----------------------------|--------------------------------------|
| Order Platform / General sudah **approved** | Order masih draft / open |
| Order belum dikirim ke Default Wave | Order sudah sukses “send” (hilang dari list) |
| Mau cek order bermasalah (Failed Process) atau yang sedang diproses | Qty barang sudah mulai keluar dari order |

---

## 3. Alur kerja standar

Happy path: order approved masuk list → cek error → kirim ke Default Wave → order hilang dari list → lanjut Waves Management / Picking.

```mermaid
flowchart TD
    A["Buka Omni → Unassign Wave"] --> B["Set Processing Order Date\njika perlu"]
    B --> C["Cek list order approved"]
    C --> D{"Ada tanda Error Flag?"}
    D -->|Ya| E["Perbaiki data / Refresh stok"]
    E --> C
    D -->|Tidak| F["Send to Default Waves\nsingle atau bulk"]
    F --> G["Tunggu On Process selesai"]
    G --> H["Order hilang dari list\nlanjut Waves / Picking"]
```

**Keterangan langkah:**

- **Processing Date:** tanggal & jam yang dipakai sistem untuk memproses order (cek stok & dokumen gudang). **Kalau dikosongkan**, sistem memakai **waktu sekarang** (tanggal + jam — bukan 23:59:59). Kalau order lama baru bisa diproses karena stok baru ada, **ubah tanggal ke hari proses** dulu. Nilai ini sama dengan menu Skip Wave Process (satu company).
- **Cek list:** pastikan order yang dimaksud muncul. Kalau tidak, cek status approval dan apakah sudah pernah sukses dikirim.
- **Error Flag:** hover icon untuk tahu jenis masalah (produk belum terhubung, stok kurang, shipping, dll).
- **Refresh Availability Stock:** khusus setelah stok digudang sudah ditambah — membersihkan tanda “stok tidak cukup”.
- **Send single:** tombol di kolom Action per baris.
- **Send bulk:** centang beberapa baris → toolbar **Send to Default Waves** di atas tabel.
- **On Process:** order sedang diproses sistem; tunggu sampai selesai. Sukses = hilang dari list. Gagal = kembali ke list (sering masuk Failed Process).

---

## 4. Processing Date

Field date-time di **kiri** tombol **Refresh Availability Stock** (nama docs lama: Processing Order Date).

| Aturan | Artinya untuk operator |
|--------|------------------------|
| Satu tanggal untuk semua order yang kamu kirim **dan** cek stok | Tidak perlu set tanggal per order |
| Shared dengan Skip Wave Process | Ubah di sini = ikut di menu itu (company yang sama) |
| Field kosong | Sistem memakai **waktu sekarang** (tanggal + jam) — bukan jam 23:59:59 |
| Setelah kamu ubah & simpan | Sistem mengingat pilihan terakhir |
| Tidak bisa simpan | Tanggal di masa depan, atau periode akuntansi sudah ditutup |

**Contoh:** Order masuk 27 Juli, stok baru ready 28 Juli → set tanggal processing ke **28 Juli** baru klik Send / Refresh.

**Penting:** Icon **Unavailable Stock** di Error Flag juga dievaluasi memakai tanggal ini. Kalau tanggal processing masih di masa lalu (mis. April) sementara stok baru masuk September, flag bisa tetap “stok kurang” meski stok fisik sudah ada.

---

## 5. Pill Failed Process & Error Flag

Pill **Failed Process** memfilter order yang bermasalah dan perlu dicek sebelum dikirim ke gudang.

| Tanda (Error Flag) | Artinya (awam) | Biasanya perbaiki di |
|--------------------|----------------|----------------------|
| Shipping | Layanan kirim belum terhubung / berat-dimensi bermasalah | Binding shipping, data produk |
| Bind | Produk order belum terhubung ke produk sistem | Product Binding |
| COA | Pengaturan akun produk belum lengkap | Product COA |
| Stock / Unavailable Stock | Stok di gudang proses kurang **pada tanggal Processing Order Date** (atau “sekarang” jika tanggal kosong) | Stock In / Transfer, **atau** ubah Processing Order Date ke tanggal stok ready, lalu Refresh |
| Price | Harga jual kosong | Edit order / sync platform |
| Bundle | Isi bundle tidak lengkap | System Product Bundle |
| Warehouse | Gudang proses store belum di-set | Setting store / default warehouse |
| Cancelled | Order dibatalkan di platform | Ikuti SOP cancel |
| Broken data | Data platform tidak lengkap | Perbaiki data order |

Satu order bisa punya beberapa tanda sekaligus. Hover icon stock → tooltip berisi WH Process, pesan FIFO, dan **Last Checked**.

**Last Checked (Expected):** harus sama dengan tanggal yang dipakai cek stok (= Processing Order Date, atau waktu cek jika tanggal kosong). Kalau tooltip menampilkan “hari ini” sementara Processing Order Date masih tanggal lama, itu residual tampilan — percaya hasil FIFO ke tanggal processing, bukan ke label Last Checked saja.

**Contoh kasus:** SO `SKU-PPL-RET-001` inbound 01-09-2026, Processing Order Date = 21-04-2026 → Unavailable Stock (FIFO invalid). Last Checked yang benar = 21-04-2026 13:10:13, bukan waktu job di September.

> Kadang order masuk Failed Process **tanpa** icon di kolom Error Flag — biasanya karena store belum punya gudang proses. Cek setting warehouse di store terkait. Perbaikan perilaku tampilan sudah terdaftar.

---

## 6. Pill On Process to Default Waves

Menampilkan order yang **sedang diproses** kirim ke gudang, lengkap dengan jumlah order. Pill ini dan Failed Process tidak bisa aktif bersamaan — pilih salah satu.

---

## 7. Refresh Availability Stock

Tombol ini **hanya** untuk masalah stok:

1. Sistem cek ulang stok di gudang proses memakai **Processing Order Date** (atau sekarang jika tanggal kosong) — sama seperti saat Send / muncul Error Flag.
2. Kalau sudah cukup **pada tanggal itu** → tanda stock error hilang.
3. Tanda lain (bind, shipping, COA, dll) **tidak** hilang — harus diperbaiki manual dulu.

Setelah refresh sukses, baru retry **Send to Default Waves**.

> Stok fisik “hari ini” tidak otomatis membersihkan flag kalau Processing Order Date masih di tanggal sebelum stok masuk — ubah tanggal processing dulu.

---

## 8. Send Wave Logs

Buka **Log Data** untuk melihat histori kirim ke Default Wave: sukses/gagal, pesan error, waktu mulai/selesai, siapa yang proses.

- Satu baris = satu order (meski kamu kirim lewat bulk).
- Log dari menu **Skip Wave Process** juga muncul di sini.

### Export with Details per produk

**Export with Details** mengeluarkan satu baris per produk dalam order, dengan 23 kolom yang urutannya tetap. Produk Bundle ditampilkan beserta isinya, termasuk isi bundle yang bertipe SKU Random.

## Aturan FIFO baru (TO-BE)

**Belum dirilis.** Saat **Send to Default Waves**, sistem memilih stok yang paling lama dibeli. Hasilnya tetap bisa dicek di **Send Wave Logs**. Sistem tetap mengutamakan satu rak yang cukup, lalu mengambil stok dengan **Purchase Inbound Date** paling lama. Kalau tanggal itu kosong, dipakai tanggal masuk gudang. Penjelasan: [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 9. Troubleshooting

| Gejala | Penyebab umum | Solusi |
|--------|---------------|--------|
| Order tidak muncul di list | Belum approved, sudah sukses dikirim, atau (General) setting proses ke wave dimatikan | Cek status order & setting terkait |
| Ada tanda merah di Error Flag | Data master/order belum lengkap | Hover flag → perbaiki sesuai jenis → Send ulang |
| Failed Process tanpa icon error | Store belum punya gudang proses | Cek setting warehouse store |
| Tombol kirim tidak bisa / abu-abu | Order sedang On Process, atau setting mematikan proses untuk tipe tertentu | Tunggu proses selesai / cek setting |
| Sudah kirim tapi muncul lagi di list | Proses gagal di tengah | Buka Send Wave Logs, baca pesan error |
| Stok sudah ditambah tapi masih stock error | Processing Order Date masih sebelum tanggal stok masuk, atau data belum di-refresh | Set **Processing Order Date** ke tanggal stok ready → **Refresh Availability Stock** |
| Last Checked di tooltip beda dari Processing Order Date | Residual tampilan (waktu job vs tanggal evaluasi stok) | Percaya FIFO ke Processing Order Date; Expected Last Checked = tanggal itu |
| Tidak bisa ubah Processing Order Date | Tanggal di periode akuntansi tertutup | Pilih tanggal di periode yang masih terbuka |
| Order lama gagal padahal stok baru ada | Tanggal processing masih di tanggal order lama | Set **Processing Order Date** ke tanggal stok ready |
| Angka pill Failed Process beda dengan jumlah baris filter | Perbedaan cakupan hitungan vs filter | Percaya isi tabel setelah filter; perbaikan konsistensi sudah terdaftar |
| Order sudah void setelah Send tapi stok masih reserved | Void belum melepas reserve wave (AS-IS) | Eskalasi tech/QA — ETM-17110; data orphan ETM-17109 |
| Order masuk wave dua kali / stok ditahan melebihi jumlah order | Tombol **Send to Default Waves** terkirim dua kali bersamaan (klik ganda atau dua admin) | Laporkan kode SO ke tim IT — perbaikan sudah terdaftar. Klik sekali, tunggu pesan muncul |
| (Aturan baru) Send ditolak "sedang diproses di Skip Wave Process" | Order sudah dipegang batch Skip Wave milik rekan | Biarkan batch itu yang memproses; pantau di Skip Wave Process |
| Tanggal dokumen gudang beda dari Processing Date yang saya isi | Rekan mengganti Processing Date saat antrean Send masih berjalan | Sepakati satu orang yang mengubah tanggal; tunggu On Process selesai sebelum mengganti. Aturan baru: tanggal ikut saat tombol diklik |

---

## 10. FAQ

**Q: Apa bedanya Unassign Wave dengan Skip Wave Process?**  
A: Unassign Wave = kirim ke Default Wave saja. Skip Wave Process = shortcut batch yang lanjut sampai shipped, tapi langkah wave-nya memakai aturan yang sama dan log-nya sama. Keduanya share **Processing Order Date**.

**Q: Setelah Send, order di-void — stok harusnya ke mana?**  
A: Harus kembali **available**. Kalau masih reserved, itu gap yang sedang diperbaiki (ETM-17110).

**Q: Harus perbaiki semua error dulu baru boleh Send?**  
A: Ya untuk error non-stok. Untuk stok, bisa coba Refresh dulu kalau stok fisik sudah cukup.

**Q: Kenapa General order saya tidak muncul?**  
A: Cek Order Process Setting — jika proses ke wave dimatikan, hanya order Platform yang masuk list ini.

**Q: Processing Order Date diubah kolega saya — kenapa ikut berubah?**  
A: Nilai per company, bukan per user. Semua user company yang sama memakai tanggal yang sama.

**Q: Siapa yang menang kalau dua admin atau dua menu memproses order yang sama?**
A: Aturan baru (sedang dikerjakan tim IT): kalau dua orang atau dua menu memproses order yang sama, yang lebih dulu mengeksekusi yang memproses. Yang kedua ditolak dengan pesan yang menyebut menu dan nama pemegangnya. Penjelasan bergambar: https://n8n.olshoperp.com/webhook/processing-order-siapa-duluan

**Q: Processing Date tidak saya isi — order bertanggal apa?**
A: Aturan baru: order tetap tanpa tanggal sampai Pick List dibuat (tanggal = waktu klik **Generate Pick List**) atau di-Skip Processing (tanggal Skip Processing atau waktu proses).

**Q: Apa arti kolom Queued At dan Processing Date (Captured) di Send Wave Logs? (aturan baru)**
A: **Queued At** = waktu Anda klik Send. **Started At** bisa lebih lambat saat antrean padat. **Processing Date (Captured)** = tanggal yang dipakai order itu; tanda "–" berarti tidak diisi.
