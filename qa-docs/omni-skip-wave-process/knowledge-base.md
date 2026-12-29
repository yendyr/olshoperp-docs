---
doc_type: knowledge-base
menu: omni-skip-wave-process
menu_name: "Skip Wave Process"
version: 1.13
last_updated: 2026-12-29
owner: QA - Yemima
status: review
aliases: [skip wave process, skip wave upload, upload order to wave and ship, processing order date, processing date]
audience: operator
---

# Skip Wave Process — Knowledge Base (Operator)

**Audience:** Warehouse Operation / Fulfillment Lead, Support  
**Route:** `/omni/skip-wave-process`

---

## 1. Apa itu Skip Wave Process?

Menu ini untuk **upload daftar order** (Excel) agar sistem otomatis:

1. Mengirim order ke Default Wave, **dan**
2. Melanjutkan proses gudang sampai **shipped** (picking → checking → packing → collecting → Delivery Order)

Tanpa bolak-balik menu Unassign Wave dan Skip Processing.

---

## 2. Kapan dipakai?

| ✅ Pakai jika | ❌ Jangan harapkan jika |
|---------------|-------------------------|
| Banyak order approved yang belum masuk Default Wave | Order sudah di-wave / sudah shipped |
| Mau proses sampai shipped dalam satu batch | Ada 1 baris salah di file — **seluruh file gagal** di Import (harus diperbaiki dulu) |
| Siap menunggu antrian jika ada batch lain yang sedang jalan | Mau pilih order dari list (menu ini khusus upload) |
| Siap menunggu jeda **10 menit** antar file (TO-BE ETM-16582) | Harap file berikutnya langsung start saat file sebelumnya Completed (tanpa jeda) |
| (AS-IS ETM-16443 · diganti) Kuota aktif masih ada slot | Tombol Import disabled karena sudah 9 In Queue / 10 aktif — diganti pendekatan delay ETM-16582 |

---

## 3. Alur kerja standar

```mermaid
flowchart TD
    A["Set Processing Date"] --> B["Download template Order No"]
    B --> C["Isi Order No di Excel"]
    C --> D["Upload di Skip Wave Process"]
    D --> E{"Validasi file OK?"}
    E -->|Tidak| F["Cek Log Data → perbaiki → upload ulang"]
    E -->|Ya| G["Batch masuk antrian"]
    G --> H["Pantau Wave Progress & Skip Processing"]
    H --> I["Selesai: Completed at …"]
```

**Keterangan langkah:**

- **Processing Date:** tanggal & jam yang dipakai sistem untuk **seluruh** proses batch (kirim wave → pick → check → pack → collect → ship, termasuk pergerakan stok). Ada di pojok kiri atas. **Kalau dikosongkan**, sistem memakai **waktu sekarang** (tanggal + jam saat upload — bukan jam 23:59:59). Tanggal itu dikunci saat upload: walau batch baru diproses besok atau beberapa hari kemudian, dokumen sampai DO tetap bertanggal waktu upload (contoh: upload 29-12-2026 08:00, diproses 01-01-2027, dokumen tetap 29-12-2026). Nilai sama dengan menu Unassign Wave (satu company).
- **Template:** hanya 1 kolom — **Order No** (boleh kode internal atau kode platform).
- **File:** `xlsx` / `xls` / `csv`. Ukuran file mengikuti limit server (tidak ada batas khusus di menu). Maksimal **1.000 order** per file.
- **All-or-nothing (Import):** satu baris gagal screening = seluruh file tidak diproses ke datalist. Perbaiki lalu upload ulang **seluruh** file. *Aturan baru (sedang dikerjakan):* order yang hanya bentrok dengan menu lain — misalnya sudah dikirim rekan lewat Unassign Wave — tidak menggagalkan file; order itu dilewati dengan alasan, sisanya tetap diproses.
- **Antrian (AS-IS sekarang · [ETM-16443](https://erpintegration.atlassian.net/browse/ETM-16443)):** maks **10 file aktif** global — **9** In Queue + **1** Pending/Processing. Saat penuh, tombol **Import disabled** + tooltip EN.
- **Antrian (TO-BE [ETM-16582](https://erpintegration.atlassian.net/browse/ETM-16582)):** **tanpa** limit jumlah file. Tetap proses **satu batch** sekaligus. Setelah batch selesai (`Completed`/`Failed`), sistem menunggu **10 menit** baru start file **In Queue** berikutnya — supaya server ada jeda istirahat. Fungsi limit 10 **tidak dihapus** (dikomentari di kode).
- **Progress:** Wave Progress = sudah masuk Default Wave; Skip Processing = sudah sampai Shipped.
- **Tidak ada tombol Retry** untuk batch gagal validasi import — perbaikan = upload ulang.
- **Redispatch:** kalau progress sudah hampir selesai tetapi status batch masih “Processing” lama (diam lebih dari 60 menit), gunakan **Redispatch**.
- **Setelah Completed:** sistem masih bisa sibuk menghitung stok / sync marketplace di belakang layar — itu normal.

---

## 4. Processing Date

Field date-time di **pojok kiri atas** halaman Skip Wave Process.

| Aturan | Artinya untuk operator |
|--------|------------------------|
| Satu tanggal untuk seluruh order di upload | Tidak set per Order No di Excel |
| Shared dengan Unassign Wave | Ubah di sini = ikut di menu itu |
| Field kosong | Saat upload, sistem pakai **waktu sekarang** (tanggal + jam) |
| Setelah diisi & disimpan | Sistem mengingat pilihan terakhir |
| Order lebih baru dari Processing Date | Import bisa **sukses**, tetapi order **gagal di Wave** — naikkan Processing Date lalu upload ulang |
| Tidak bisa simpan | Periode akuntansi tanggal itu sudah ditutup / tanggal di masa depan |

---

## 5. Istilah penting

| Istilah | Arti awam |
|---------|-----------|
| All-or-nothing | Satu data salah di Import → semua di file ikut gagal screening |
| In Queue / Pending / Processing / Completed | Menunggu · dipilih sistem · sedang jalan · selesai |
| Batch Code | Kode satu kali upload (`SW-…`) |
| Wave Progress | Berapa order sudah masuk Default Wave |
| Skip Processing (kolom) | Berapa order sudah sampai Shipped |
| Import Failed vs Wave Failed | Screening file gagal vs order gagal saat kirim ke wave (bisa beda penyebab) |
| Lock | Sistem menahan agar order sama tidak diproses dua batch sekaligus |

---

## 6. Log Data

Toolbar **Log Data** membuka riwayat:

### Import Logs

- **Total Order Processed** `{sudah divalidasi}/{total file}` — klik untuk lihat per Order No (Success/Failed + pesan).
- **Status Success** = semua baris lolos screening → batch muncul di list utama.
- **Status Failed** = ada baris bermasalah → batch **tidak** muncul di list utama; perbaiki file.
- **File Name** bisa didownload **maks 24 jam** sejak upload.
- Contoh pesan screening: Order not found · Duplicate · different company · Invalid transaction status · Invalid wave status · lock batch lain.

### Audit Log

Riwayat perubahan data user (termasuk ubah Processing Date).

## Aturan FIFO baru (TO-BE)

**Belum dirilis.** Saat upload order, sistem memilih stok yang paling lama dibeli, dan Stock ID itu diteruskan sampai DO. Sistem tetap mengutamakan satu rak yang cukup, lalu mengambil stok dengan **Purchase Inbound Date** paling lama. Kalau tanggal itu kosong, dipakai tanggal masuk gudang. Penjelasan: [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

---

## 7. Troubleshooting

| Gejala | Penyebab umum | Solusi |
|--------|---------------|--------|
| Seluruh batch gagal padahal cuma 1 salah | All-or-nothing Import | Buka modal detail, perbaiki baris Failed, upload ulang seluruh file |
| Import Success tapi Wave Failed (pesan Processing Date) | Trx date order lebih baru dari Processing Date | Naikkan Processing Date ≥ trx date order, lalu upload ulang |
| Total Processed < total file | Validasi masih jalan | Tunggu sampai angka sama |
| Lama di Pending / In Queue | Ada batch lain masih Processing | Tunggu batch aktif selesai (bisa dari company lain) |
| Tombol Import disabled (AS-IS ETM-16443) | Kuota aktif penuh (9 In Queue dan/atau total 10 aktif, global) | Tunggu slot kosong; setelah ETM-16582: Import tidak lagi di-disable karena kuota |
| File In Queue lama setelah batch Completed (TO-BE ETM-16582) | Delay **10 menit** antar selesai → start berikutnya | Tunggu jeda; normal, bukan error |
| Progress hampir penuh, status masih Processing lama | Penutup otomatis batch tidak jalan | Diam > 60 menit → **Redispatch**; jika gagal, eskalasi Support/DevOps |
| Layar Completed tapi sistem masih lambat | Pekerjaan hitung stok / sync masih mengantre | Jeda upload batch besar berikutnya |
| File tidak bisa didownload | Lewat 24 jam | Simpan salinan file sendiri sejak awal |
| Tidak bisa ubah Processing Date | Periode akuntansi tertutup / tanggal future | Pilih tanggal di periode terbuka, tidak di masa depan |
| Order lama gagal padahal stok baru ada | Tanggal processing masih sebelum stok ready | Set **Processing Date** ke tanggal stok ready lalu upload ulang |
| Upload bilang valid, tapi batch Failed semua | Order sudah lebih dulu dikirim rekan lewat Unassign Wave | Cek log batch. Aturan baru: order seperti ini ditolak saat upload dengan alasannya dan Anda mendapat notifikasi ringkasan per alasan. Daftar lengkap order yang gagal ada di log batch |
| Pesan tolak "Must be Approved or Processed" padahal order Approved | Tampilan status di pesan belum benar | Perbaikan terdaftar; cek status order di Unassign Wave |

---

## 8. FAQ

**Q: Beda dengan Skip Processing?**  
A: Skip Processing = pilih order yang **sudah** di Default Wave dari list. Skip Wave Process = **upload** order yang belum di-wave, lalu otomatis sampai shipped.

**Q: Beda dengan Unassign Wave?**  
A: Unassign Wave hanya sampai Default Wave. Menu ini lanjut otomatis ke skip sampai shipped. Keduanya share **Processing Date**.

**Q: Waves Management ikut?**  
A: Tidak — setelah masuk Default Wave langsung lanjut skip processing.

**Q: Processing Date diubah kolega — kenapa ikut berubah?**  
A: Nilai per company, bukan per user.

**Q: Field Processing Date kosong — jamnya jadi apa?**  
A: Sistem pakai **waktu sekarang** saat upload (tanggal + jam), bukan 23:59:59.

**Q: Progress penuh tapi status batch tidak Completed?**  
A: Coba **Redispatch** setelah batch diam lebih dari 60 menit.

**Q: Ada panduan antrean job untuk Support/DevOps?**  
A: Ya — lihat dokumentasi [Horizon Jobs — Skip Wave pipeline](../horizon-jobs/pipelines/skip-wave-process.md) atau [Horizon Jobs KB](../horizon-jobs/knowledge-base.md).

**Q: Kenapa Import tidak bisa diklik / disabled? (AS-IS ETM-16443)**  
A: Kuota file aktif penuh — maks 9 In Queue + 1 Pending/Processing (semua company). Hover tombol untuk penjelasan. **TO-BE ETM-16582:** limit ini diganti delay 10 menit; Import tidak dibatasi jumlah file.

**Q: Kenapa file berikutnya tidak langsung jalan setelah Completed? (TO-BE ETM-16582)**  
A: Ada jeda **10 menit** setelah batch selesai sebelum In Queue berikutnya start — menjaga beban server.

**Q: Siapa yang memproses kalau saya upload dan rekan menekan Send di Unassign Wave bersamaan?**
A: Aturan baru (sedang dikerjakan tim IT): kalau dua orang atau dua menu memproses order yang sama, yang lebih dulu mengeksekusi yang memproses. Yang kedua ditolak dengan pesan yang menyebut menu dan nama pemegangnya. Penjelasan bergambar: https://n8n.olshoperp.com/webhook/processing-order-siapa-duluan

**Q: Skip Wave Date tidak saya isi — dokumen bertanggal apa? (aturan baru)**
A: Batch tidak bertanggal; tiap tahap (wave, pick, check, pack, kirim) memakai waktu saat tahap itu dikerjakan, bukan waktu upload.
