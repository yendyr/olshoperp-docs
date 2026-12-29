---
doc_type: user-guide
menu: omni-skip-wave-process
menu_name: "Skip Wave Process"
version: 1.10
last_updated: 2026-12-29
source_docs: [requirement.md, knowledge-base.md, technical.md]
source_version: 1.13
owner: QA - Yemima
status: review
---

# Skip Wave Process — Panduan Pengguna

**Siapa yang baca panduan ini:** warehouse ops, fulfillment lead, support  
**Menu di sistem:** Omni → Skip Wave Process

---

## 1. Apa Itu & Kenapa Penting

Skip Wave Process memproses banyak order sekaligus lewat **upload Excel**: sistem mengirim order ke Default Wave lalu otomatis menyelesaikan tahap gudang sampai **shipped**.

Cocok saat volume tinggi dan kamu tidak ingin bolak-balik Unassign Wave lalu Skip Processing.

---

## 2. Overview Flow & Proses Bisnis

### Rantai proses

```mermaid
flowchart LR
    Upload[Upload Excel] --> Valid[Validasi file]
    Valid --> Wave[Masuk Default Wave]
    Wave --> Skip[Skip Processing otomatis]
    Skip --> Ship[Shipped]
```

**Versi teks:**

1. Siapkan file berisi daftar **Order No**.
2. Cek / set **Processing Date** (pojok kiri atas).
3. Upload di Skip Wave Process.
4. Sistem memvalidasi semua baris.
5. Jika lolos, batch masuk antrian → kirim ke Default Wave → skip sampai shipped.
6. Pantau progress di list sampai status **Completed**.

🎬 [Interactive demo akan ditambahkan di sini]

### Status batch

| Status | Artinya |
|--------|---------|
| In Queue | Lolos validasi; menunggu giliran |
| Pending / Processing | Sedang diproses sistem |
| Completed | Selesai (sukses penuh, sebagian, atau gagal di awal) |
| Failed | Wave tidak menemukan order yang bisa diproses |

---

## 3. Sebelum Mulai (Flow Sebelum)

Pastikan:

- **Processing Date** sesuai hari proses. Kalau dikosongkan, sistem memakai **waktu sekarang** (tanggal + jam saat upload) untuk seluruh dokumen sampai DO, walau batch baru diproses belakangan. Order lama dengan stok baru ready → set ke tanggal stok ready. Order yang tanggalnya lebih baru dari Processing Date akan gagal di tahap Wave (bukan saat Import).
- Order **approved** (atau processed) dan **belum** masuk Default Wave.
- Order milik **company** yang sedang kamu login.
- Order No **tidak duplikat** dalam satu file.
- Setup gudang (lokasi tahap + binding shipper 3PL) sudah siap.
- File pakai template: header **Order No**, format `xlsx` / `xls` / `csv`, maksimal **1.000** baris.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 4. Setelah Selesai (Flow Sesudah)

- Batch **Completed** → cek Wave Progress & angka Shipped.
- Kalau ada masalah pengiriman setelah shipped → menu **Failed Ship**.
- Batch gagal validasi Import → buka **Log Data**, perbaiki file, **upload ulang seluruh file**.
- Import sukses tapi Wave Failed karena Processing Date → naikkan Processing Date, lalu upload ulang.
- Progress hampir penuh tetapi status masih **Processing** lama (diam lebih dari 60 menit) → coba **Redispatch**.
- Setelah status Completed, sistem masih bisa sibuk di belakang layar (hitung stok / sync marketplace). Wajar — jangan langsung upload batch besar beruntun tanpa jeda.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 5. Yang Perlu Diperhatikan

- **Processing Date** di pojok kiri atas dipakai **seluruh** order dalam file — sama dengan Unassign Wave (satu company).
- Field kosong = sistem pakai waktu sekarang saat upload (bukan jam 23:59:59).
- Tidak bisa simpan tanggal di periode akuntansi yang sudah ditutup atau di masa depan.
- Kalau **satu** Order No salah / tidak ketemu / duplikat, **seluruh file gagal** di Import — tidak ada yang lanjut.
- Boleh upload banyak file, tapi sistem proses **satu per satu** sampai selesai.
- **AS-IS (ETM-16443):** maks **10 file aktif** — Import disabled jika penuh.
- **TO-BE (ETM-16582):** **tanpa** batas jumlah file. Setelah satu file selesai, sistem menunggu **10 menit** baru memulai file In Queue berikutnya (jeda server).
- Progress Wave = sudah di Default Wave; kolom Skip Processing = sudah sampai Shipped.
- File di Log Data hanya bisa didownload **24 jam**.
- Tidak ada tombol “lanjutkan hanya yang sukses” — perbaikan = upload ulang.
- Batch bisa menunggu lama jika ada batch lain yang masih jalan (termasuk dari company lain).
- Satu batch macet di Processing bisa menahan **semua** file yang menunggu.
- **Aturan baru (sedang dikerjakan):** kalau order di file kamu sudah lebih dulu dikirim rekan lewat Unassign Wave, order itu ditolak saat upload dengan alasannya — bukan diterima lalu gagal belakangan.
- **Aturan baru:** kalau batch kamu punya order yang gagal, kamu mendapat 1 notifikasi berisi ringkasan per alasan: jumlah order dan maksimal 3 contoh kode order. Daftar lengkapnya ada di log batch.
- Kalau **Skip Wave Date** dikosongkan, dokumen bertanggal **waktu kamu upload**, bukan waktu batch diproses. Contoh: upload 29-12-2026 08:00, antrean panjang, baru diproses 01-01-2027 — dokumen tetap bertanggal 29-12-2026.
- **(TO-BE)** Saat upload order, sistem memilih stok yang paling lama dibeli, dan Stock ID itu diteruskan sampai DO. Lihat [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 6. Langkah-Langkah (Step by Step)

1. Buka **Omni → Skip Wave Process**.
2. Cek / set **Processing Date** (pojok kiri atas). Hover tooltip untuk ringkasan aturan.
3. Klik **Import** → download template.
4. Isi kolom **Order No** (satu order per baris).
5. Upload file.
6. Cek toast / **Log Data** — pastikan import sukses.
7. Di list utama, pantau **Wave Progress** dan **Skip Processing** sampai Completed.
8. Jika gagal Import: klik **Total Order Processed** di Log Data → baca pesan per baris → perbaiki → upload ulang.
9. Jika gagal Wave karena tanggal: sesuaikan Processing Date → upload ulang.

🎬 [Interactive demo akan ditambahkan di sini]

---

## 7. Tips & Hal yang Sering Bikin Bingung

- **Semua gagal padahal cuma 1 salah** — memang begitu di Import (all-or-nothing) kalau isi file salah (Order No salah, beda company, dobel). **Aturan baru (sedang dikerjakan):** order yang hanya bentrok dengan menu lain dilewati dengan alasan, order lain tetap diproses.
- **Import Success tapi Wave Failed (Processing Date)** — tanggal order lebih baru dari Processing Date; naikkan tanggalnya.
- **Angka Processed masih naik** — validasi masih berjalan di background.
- **Lama Pending / In Queue** — tunggu batch aktif lain selesai.
- **Import disabled (AS-IS ETM-16443)** — kuota 10 aktif penuh; setelah ETM-16582 diganti delay 10 menit (tanpa disable Import karena jumlah file).
- **In Queue lama setelah Completed (TO-BE ETM-16582)** — tunggu jeda **10 menit**; itu perilaku normal.
- **Progress penuh tapi status belum Completed** — setelah diam lebih dari 60 menit, coba **Redispatch**.
- **Completed tapi sistem masih lambat** — pekerjaan hitung stok / sync masih mengantre; jeda dulu sebelum upload besar berikutnya.
- **Order stok terlambat** — set Processing Date ke tanggal stok ready.
- **Beda Skip Processing menu** — itu untuk order yang sudah di wave, dipilih dari list.
- **Beda Unassign Wave** — itu hanya sampai Default Wave, tidak auto sampai shipped; tanggal processing-nya sama.
- **Waves Management** — tidak dipakai di jalur ini (langsung skip setelah Default Wave).

---

## 8. Referensi

| Butuh | Buka |
|-------|------|
| Aturan & gap QA | [requirement.md](./requirement.md) |
| Troubleshooting | [knowledge-base.md](./knowledge-base.md) |
| API, job, lock, cron | [technical.md](./technical.md) |
| Antrean Horizon (ops/DevOps) | [../horizon-jobs/](../horizon-jobs/) |

**Related menus:** [Unassign Wave](../omni-unassign-wave/) · [Skip Processing](../omni-skip-processing/) · [Order Process](../omni-process-summary/) · Delivery Order · Failed Ship
