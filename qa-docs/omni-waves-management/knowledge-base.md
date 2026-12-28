---
doc_type: knowledge-base
menu: omni-waves-management
menu_name: "Waves Management"
version: 2.5
last_updated: 2026-12-28
owner: QA - Yemima
status: review
aliases: [waves management, automated distribution, default waves, revert wave, generate pick list]
audience: operator
---

# Waves Management — Knowledge Base (Operator)

**Audience:** Warehouse Operation / Fulfillment Lead, Support  
**Route:** `/omni/waves-management`

---

## 1. Apa itu Waves Management?

Waves Management mengatur **kelompok order (dan transfer)** yang siap dipicking bareng. Sistem bisa **otomatis memindahkan** order dari tampungan utama (**Default Waves**) ke kelompok khusus (wave) sesuai aturan yang kamu buat — misalnya platform, store, rak, atau produk tertentu.

Dua tab:

| Tab | Untuk apa |
|-----|-----------|
| **Sales Order** | Order marketplace/general → distribusi ke wave → Generate Pick List |
| **Waves Transfer** | Transfer antar gudang yang butuh picking list |

---

## 2. Kapan dipakai?

| ✅ Pakai jika | ❌ Jangan harapkan jika |
|---------------|-------------------------|
| Order sudah dikirim ke Default Waves (dari Unassign Wave) | Order belum lewat Unassign Wave |
| Mau mengelompokkan picking biar lebih efisien | Mau edit wave sambil automasi masih ON |
| Transfer External dibuat dengan opsi picking list dan sudah di-approve | Transfer tanpa opsi picking list |

---

## 3. Alur kerja standar (Sales Order)

```mermaid
flowchart TD
    A["Buka Waves Management\ntab Sales Order"] --> B{"Mau ubah aturan wave?"}
    B -->|Ya| C["Matikan Automated Distribution"]
    C --> D["Revert jika perlu kosongkan wave"]
    D --> E["Create / Edit wave"]
    E --> F["Nyalakan lagi Automated Distribution"]
    B -->|Tidak| F
    F --> G["Tunggu distribusi otomatis"]
    G --> H["Generate Pick List\ndi wave hasil create"]
    H --> I["Tim gudang picking"]
```

**Keterangan langkah:**

- **Automated Distribution ON:** sistem memindahkan order dari Default Waves ke wave yang cocok, sesuai interval (biasanya tiap beberapa menit).
- **Edit / hapus wave:** hanya saat toggle **OFF**.
- **Revert:** mengembalikan **semua** order di wave khusus ke Default Waves. Mematikan toggle saja **tidak** mengembalikan order.
- **Generate Pick List:** tombol di baris wave yang kamu buat (bukan di Default Waves).
- **Choose Warehouse:** memfilter angka total di kolom (berapa SO/SKU di gudang itu), bukan menyembunyikan baris wave.

---

## 4. Istilah penting

| Istilah | Arti awam |
|---------|-----------|
| **Wave** | Kelompok order/transfer siap pick bareng |
| **Default Waves** | Tampungan utama — order menunggu sebelum masuk kelompok khusus |
| **Automated Distribution** | Proses otomatis mengelompokkan order |
| **Priority** | Urutan wave mana dicek lebih dulu (angka lebih kecil = lebih dulu) |
| **Any / All** | Cukup salah satu syarat, atau harus semua terpenuhi |
| **Exact Match** (produk) | Isi SKU order harus sama persis dengan daftar di wave |
| **Revert** | Kembalikan semua order dari wave khusus ke Default Waves |
| **Picking List** | Daftar barang yang diambil gudang dalam satu dokumen |

---

## 5. Membuat / mengubah wave

Saat Create/Edit, isi aturan kelompok (nama, store wajib, label group, platform/building/rack/shipper opsional), aturan pecah picking list (max order, SKU, berat, dll), dan opsional **Assign Specific Product**.

**Tips:**

- Kosongkan platform di form → dianggap semua platform (sesuai tooltip).
- Centang “Grouped by stores” → sistem ikut mencentang “Grouped by platform”.
- Setelah ubah Building, pilih ulang Rack yang masih di bawah building itu.
- Default Waves **tidak bisa** diedit atau dihapus.

> Field **Minimum order** saat ini lebih ke tampilan di list; belum jadi penahan otomatis agar order menunggu sampai jumlah minimum terpenuhi. Perbaikan sudah terdaftar.

---

## 6. Tab Waves Transfer

- Hanya ada **Default Waves** transfer.
- Tidak ada toggle distribusi / Revert / Create wave baru.
- Transfer muncul jika: dibuat dengan **With Picking List**, sudah **approve**, belum punya picking list.
- Generate picking list bisa manual/bulk; biasanya satu transfer → satu picking list.
- Angka di kolom picking list bisa diklik untuk melihat daftar dokumen.

## Aturan FIFO baru (TO-BE)

**Belum dirilis.** Lokasi rak dan Stock ID di Picking List hasil wave mengikuti stok yang paling lama dibeli. Sistem tetap mengutamakan satu rak yang cukup, lalu mengambil stok dengan **Purchase Inbound Date** paling lama. Kalau tanggal itu kosong, dipakai tanggal masuk gudang. Penjelasan: [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 7. Troubleshooting

| Gejala | Penyebab umum | Solusi |
|--------|---------------|--------|
| Order menumpuk di Default Waves | Toggle OFF, atau tidak cocok kriteria wave manapun | Nyalakan toggle; cek aturan wave & Last success attempt |
| Tidak bisa ubah wave | Toggle masih ON | Matikan Automated Distribution |
| Toggle OFF tapi order tidak balik | Pause ≠ Revert | Klik **Revert** |
| Tidak bisa hapus wave | Masih ada order di dalamnya, atau itu Default Waves | Revert dulu / jangan hapus Default |
| Transfer tidak muncul | Belum approve, atau tanpa opsi picking list, atau sudah punya PL | Cek flag & status transfer |
| Label angka di tab Transfer membingungkan | Penamaan kolom beda dari tab SO | Percaya tooltip/konteks; perbaikan label sudah terdaftar |
| Order sudah void tapi stok masih reserved / masih “nempel” di wave | Void belum membersihkan reserve wave (AS-IS) | Eskalasi tech/QA — perbaikan di menu Sales Order (ETM-17110); jangan generate PL ulang untuk SO void |
| Tanggal Pick List manual = waktu klik, bukan Processing Date order | Perbaikan sudah terdaftar | Catat kode PL dan laporkan bila tanggal dipakai untuk laporan |
| Generate Pick List bersamaan dengan rekan yang Skip Processing | Hanya satu yang jalan (data aman), tapi yang kalah tidak diberi tahu | Aturan baru: order dilewati dengan alasan |

---

## 8. FAQ

**Q: Matikan toggle = order hilang dari wave?**  
A: Tidak. Order tetap di wave sampai kamu **Revert** (atau distribusi memindahkan lagi setelah rules berubah dan toggle ON).

**Q: Order void — stok harusnya ke mana?**  
A: Harus kembali **available**. Kalau masih reserved setelah void di Wave, itu gap yang sedang diperbaiki (ETM-17110).

**Q: Kenapa Generate Pick List tidak ada di Default Waves?**  
A: Sengaja — generate dari wave hasil create user (atau jalur transfer di tab Transfer).

**Q: Beda Unassign Wave vs Waves Management?**  
A: Unassign Wave = kirim order ke Default Waves. Waves Management = kelompokkan dari Default Waves ke wave khusus + generate picking list.

**Q: Order hilang dari wave setelah di-Void?**  
A: Ya. Void Sales Order yang masih di wave mengeluarkan order itu dari wave dan mengembalikan stok yang ditahan supaya bisa dijual lagi (ETM-17110).

**Q: Siapa yang menang kalau saya Generate Pick List dan rekan Skip Processing order yang sama?**
A: Aturan baru (sedang dikerjakan tim IT): kalau dua orang atau dua menu memproses order yang sama, yang lebih dulu mengeksekusi yang memproses. Yang kedua ditolak dengan pesan yang menyebut menu dan nama pemegangnya. Penjelasan bergambar: https://n8n.olshoperp.com/webhook/processing-order-siapa-duluan
