---
doc_type: requirement
menu: omni-skip-wave-process
menu_name: "Skip Wave Process"
version: 1.13
last_updated: 2026-12-29
owner: QA - Yemima
status: review
aliases: [skip wave process, skip wave, upload skip wave, SW batch, processing order date, processing date, skip wave jobs]
---

# Skip Wave Process — Requirement Documentation

**Modul:** SupplyChain / OmniChannel  
**Prefix:** `SW-` (Skip Wave gaps)  
**Audience:** PM, Warehouse Ops, QA  
**UI route:** `/omni/skip-wave-process`  
**SoT:** `skip-wave-process-sot.md` v1.0 (20 Jul 2026)

Related: [Unassign Wave](../omni-unassign-wave/requirement.md) · [Skip Processing](../omni-skip-processing/requirement.md) · [Horizon Jobs — Skip Wave pipeline](../horizon-jobs/pipelines/skip-wave-process.md)

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.13 | 2026-12-29 | QA - Yemima | Format notifikasi batch gagal diperjelas: ringkasan per alasan, maksimal 3 contoh kode SO per alasan, 1 notifikasi per batch; daftar lengkap di log · [ETM-18719](https://erpintegration.atlassian.net/browse/ETM-18719) |
| 1.12 | 2026-12-29 | QA - Yemima | Skip Wave Date kosong = batch diisi **tanggal dan jam upload** dan dipakai sampai DO (sama dengan AS-IS); membatalkan aturan "batch tanpa tanggal" versi 1.7; GAP-SW-10 dicabut · [ETM-18717](https://erpintegration.atlassian.net/browse/ETM-18717) |
| 1.11 | 2026-12-28 | QA - Yemima | **TO-BE** FIFO Purchase Inbound Date (RQ-41, [ETM-19022](https://erpintegration.atlassian.net/browse/ETM-19022)) |
| 1.10 | 2026-12-23 | QA - Yemima | Keputusan C (ETM-18714): kesalahan isi file tetap all-or-nothing, SO bentrok menu lain dilewati dengan alasan; GAP-SW-01 sebagian terjawab |
| 1.9 | 2026-12-23 | QA - Yemima | Daftar TC RQ-40 disesuaikan: TC Remove from Wave dibatalkan (catatan internal dev) |
| 1.8 | 2026-12-23 | QA - Yemima | TO-BE RQ-40: GAP-SW-12 jeda tahap 1 ke 2: serah-terima kunci tanpa putus (ETM-18714) |
| 1.7 | 2026-12-23 | QA - Yemima | **TO-BE RQ-40**: §6.5 cek pemegang saat upload & job, job gagal hanya mengembalikan SO miliknya, Skip Wave Date kosong tetap kosong, notifikasi batch gagal; GAP-SW-08..11 · ETM-18714, 18717, 18719 |
| 1.6 | 2026-10-15 | QA - Yemima | **TO-BE** [ETM-16582](https://erpintegration.atlassian.net/browse/ETM-16582): tanpa limit jumlah file aktif; delay **10 menit** setelah batch selesai sebelum start `in_queue` berikutnya; fungsi cap ETM-16443 **dikomentari** (bukan dihapus) |
| 1.5 | 2026-10-12 | QA - Yemima | **AS-IS** [ETM-16443](https://erpintegration.atlassian.net/browse/ETM-16443): kuota aktif global maks 10 (9 `in_queue` + 1 pending/processing); Import disabled + tooltip EN — Done; diganti pendekatan delay oleh ETM-16582 |
| 1.4 | 2026-09-28 | QA - Yemima | Processing Date AS-IS: arti trx/stock, default kosong=`now()`, order trx > date = gagal Wave (bukan Import); export columns; file size = limit server |
| 1.2 | 2026-09-20 | QA - Yemima | Rujuk Horizon jobs pipeline; status macet / Redispatch; DO inline; kurangi nama class di How It Works |
| 1.1 | 2026-07-28 | QA - Yemima | TO-BE Processing Order Date per company (shared Unassign Wave); supersede GAP-SW-05 order+10m |
| 1.0 | 2026-07-20 | QA - Yemima | Initial 5-file dari SoT v1.0 + verifikasi ImportJob/cron/gaps SW-01…05 |

---

## 1. Ringkasan Eksekutif

Skip Wave Process adalah menu **upload Excel** yang menggabungkan **Send to Default Wave** (setara Unassign Wave) dan **Skip Processing** (picking → checking → packing → collecting → DO Approved / Shipped) dalam satu batch. Operator cukup upload daftar Order No — tidak perlu bolak-balik dua menu untuk ratusan–ribuan order.

| Kebutuhan | Jawaban |
|-----------|---------|
| Bulk send wave + skip sampai shipped | Satu upload → pipeline 2 fase |
| Pantau batch | Datalist Wave Progress / Skip Processing + ETA |
| Audit import | Log Data + modal detail per Order No |
| Cegah race antar batch | Sequenced queue + lock per SO |

### 1.1 Rantai proses

```mermaid
flowchart LR
    Upload[Upload Excel Order No] --> Stage1[Validasi Eligibility]
    Stage1 --> Wave[Send to Default Wave]
    Wave --> Processing[Skip Processing]
    Processing --> DO[Delivery Order Approved]
    DO --> Shipped[Status Shipped]
```

---

## 2. Prasyarat

| Prasyarat | Sumber | Catatan |
|-----------|--------|---------|
| Excel template header `Order No` | Template Import | 1 kolom saja |
| Status approved atau processed | Sales Order | Selain itu ditolak baris |
| `unassign_wave_status` ∈ {not in queue, in queue} | SO / Unassign Wave | Sudah processed tidak eligible |
| Milik company login | Sales Order | — |
| Order No unik dalam file | File | Duplikat ditolak |
| WH virtual tree lengkap + shipper↔3PL | Master / Binding | Prasyarat fase Skip Processing |
| Tidak ada batch SW lain `pending`/`processing` | Skip Wave Process | Slot proses maks 1 — GAP-SW-02 scope global |
| (AS-IS ETM-16443 · diganti ETM-16582) Kuota aktif &lt; 10 | Skip Wave Process | Maks 9 `in_queue` + 1 pending/processing (global); Import disabled jika penuh — **dinonaktifkan** (kode dikomentari) setelah ETM-16582 |
| (TO-BE ETM-16582) Jeda antrean terpenuhi | Skip Wave Process | ≥ **10 menit** sejak batch aktif terakhir `completed`/`failed` sebelum start `in_queue` berikutnya |

---

## 3. Siklus Status (batch)

```mermaid
stateDiagram-v2
    [*] --> in_queue: Validasi baris + lock OK
    in_queue --> completed: Validasi/lock gagal all-or-nothing
    in_queue --> pending: Cron pilih batch
    pending --> processing: Wave / Skip Processing jalan
    processing --> completed: Selesai sukses/partial/gagal permanen
    processing --> failed: Wave tidak punya SO prosesable
    failed --> [*]
    completed --> [*]
```

| Status | Kondisi | UI |
|--------|---------|-----|
| **In Queue** | Lolos validasi + lock; menunggu cron | Tidak ada aksi manual |
| **Pending** | Dipilih cron (tidak ada batch aktif lain) | — |
| **Processing** | Fase wave/processing async | Progress count + ETA realtime |
| **Completed** | Terminal (sukses/partial/gagal import) | “Completed at” timestamp |
| **Failed** | Terminal — wave tidak menemukan SO | Cek Log Data |

Status per-order di upload detail (Success/Failed) = label hasil, bukan FSM batch.

---

## 4. Datalist

### 4.1 Utama (`is_eligible = 1`)

| Kolom | Keterangan |
|-------|------------|
| Batch Code | `SW-…` + subline status / progress % / ETA |
| Total Order | Expected dari file (baris − header) |
| Wave Progress | `{processed}/{total}` klikable → log Unassign Wave (`WV-`) |
| Wave Details | Success / Failed / Retried |
| Skip Processing | `{shipped}/{total}` klikable → log Skip Processing (`SP-`) |
| Processing Details | Picked…Shipped Success/Failed + Total DO |
| Created By / At | Upload user & waktu |

### 4.2 Fitur

| Fitur | Perilaku |
|-------|----------|
| **Processing Date** | Date-time picker di **pojok kiri atas**. Shared per company dengan Unassign Wave (dan tampil readonly di Skip Processing). Lihat §5.1 |
| Global Search · Column Show/Hide | Standar |
| **Export** | Export baris datalist eligible. Kolom Excel: `BATCH CODE` · `TOTAL ORDERS` · `ORDERS` · `WAVE PROGRESS (%)` · `PROCESSING PROGRESS (%)` · `PICKED` + ref · `CHECKED` + ref · `PACKED` + ref · `COLLECTED` + ref · `SHIPPED` + ref · `TOTAL DO` · `DO NUMBERS` · `CREATED BY` · `CREATED AT` |
| **Import** | Download template (1 kolom **Order No**) + upload `xlsx` / `xls` / `csv`. **Tidak ada** batas ukuran file di validasi menu — mengikuti limit server/PHP. Maks **1.000** baris data |

### 4.3 Log Data — Import Logs

| Kolom | Keterangan |
|-------|------------|
| Batch Code | `SW-…` — dipakai fase berikutnya jika screening sukses |
| Total Order Processed | `{actual}/{expected}` klikable → modal detail per Order No |
| Status | **Failed** jika ≥1 baris gagal screening; **Success** jika semua valid |
| Message | Ringkasan grouping: Success / Failed partial count + arahkan ke detail; lock conflict; incomplete count |
| File Name | Re-download max **24 jam** sejak upload |
| Uploaded By / At | User & waktu upload |

**All-or-nothing:** jika screening gagal, batch **tidak** muncul di datalist utama (`is_eligible=false`) — revisi file lalu upload ulang.

**Modal detail:** judul `Skip Wave Process Details (…): {batch}` · kartu Total/Success/Failed · kolom Order No \| Trx Date · Status · Message. Search + Export di slideover.

**Tab Audit Log:** riwayat perubahan (termasuk ubah Processing Date company).

---

## 5. Form & Field

Bukan form transaksi order — upload + setting tanggal processing.

| Field | Wajib? | Validasi | Catatan |
|-------|--------|----------|---------|
| **Processing Date** | Opsional di UI (boleh clear) | Date-time valid; tidak future; fiscal period open | Per company; shared Unassign Wave — §5.1. Kosong saat upload → sistem pakai **`now()`** (tanggal **dan** jam saat itu) |
| File Import | Ya | xlsx/xls/csv; header Order No; ≥1 data; ≤1000 baris | Ukuran file: **tidak** dibatasi di validasi menu |
| Order No (isi file) | Ya | Found, unik, company, approved/processed, wave unassigned | Banyak baris |

### 5.1 Processing Date (AS-IS)

| Aturan | Detail |
|--------|--------|
| Scope | Per company; **satu nilai** untuk Skip Wave Process, Unassign Wave, dan tampilan readonly Skip Processing |
| UI | Pojok kiri atas list; placeholder *Default to current time*; boleh clear |
| Jika kosong / belum di-set | Saat upload batch, `processing_date` batch = **`now()`** — **tanggal dan jam saat ini**, bukan jam 23:59:59 |
| Persist | Setelah user simpan nilai → dipakai upload berikutnya sampai diubah/di-clear lagi |
| Pemakaian | **Semua** order di batch memakai tanggal batch ini untuk kirim wave + pick/check/pack/collect/ship (termasuk pergerakan stok) — **bukan** tanggal order individual di Excel |
| Order trx **lebih baru** dari Processing Date | **Bukan** ditolak di Import Logs. Order bisa Import Success & masuk datalist, lalu **gagal di fase Wave** dengan pesan: *The Processing Date must be on or after the Sales Order transaction date.* (lihat Wave Progress / log `WV-`) |
| Fiscal | Tolak simpan setting jika period closed/locked |

**Contoh (stok terlambat):** Order trx 27 Jul, stok ready 28 Jul → set Processing Date = 28 Jul (atau setelahnya) → upload → batch bisa lanjut.

> **TO-BE (cabang `so-processing-date`):** Processing Date Skip Wave Process berdiri sendiri, tidak menyatu dengan Unassign Wave dan Skip Processing — [ETM-18364](https://erpintegration.atlassian.net/browse/ETM-18364) / [ETM-18632](https://erpintegration.atlassian.net/browse/ETM-18632). Skip Wave Date kosong saat upload = batch diisi tanggal dan jam upload, sama seperti AS-IS ([ETM-18717](https://erpintegration.atlassian.net/browse/ETM-18717)).

**Contoh (order lebih baru dari Processing Date):** Processing Date = 20 Sep 10:00, Order No dengan trx 28 Sep → Import bisa Success → Wave Failed untuk order itu (bukan Import Failed).

---

## 6. How It Works

### 6.1 Stage 1 — Import & validasi

Upload → pre-check file (sinkron di request) → **job import** (async): validasi baris (exist, duplikat, company, tx status, wave status) → tulis detail → all-or-nothing → kunci order → set eligible.

Validasi bisnis Unassign Wave (bundle, stock, binding, COA, harga) jalan di **fase wave**, bukan stage 1 — GAP-SW-01.

**All-or-nothing:** 1 baris gagal → seluruh batch `completed`, tidak lanjut stage 2.

### 6.2 Antrian batch

**Scope:** **global** lintas company — GAP-SW-02. Eksekusi tetap **maks 1** batch `pending`/`processing` pada satu waktu.

#### AS-IS sekarang (setelah [ETM-16443](https://erpintegration.atlassian.net/browse/ETM-16443) Done)

| Slot | Status yang dihitung | Maks (global) |
|------|----------------------|---------------|
| Antrean | `in_queue` (eligible) | **9** |
| Proses | `pending` **atau** `processing` | **1** |
| Total aktif | `in_queue` + `pending` + `processing` | **10** |

Saat kuota penuh: tombol **Upload/Import** **disabled** + tooltip EN (teks di bawah) + API upload menolak.

> Maximum 10 active files allowed: up to 9 In Queue and 1 Pending/Processing (all companies). Please wait until a file finishes before uploading again.

#### TO-BE ([ETM-16582](https://erpintegration.atlassian.net/browse/ETM-16582)) — jeda antar file (ganti pendekatan limit)

| Aturan | Nilai |
|--------|-------|
| Limit jumlah file aktif / In Queue | **Tidak ada** (upload boleh tanpa cap 10) |
| Slot proses | Tetap **1** (`pending`/`processing`) |
| Delay | **10 menit** setelah batch aktif selesai (`completed` **atau** `failed`) sebelum dispatch / start batch `in_queue` berikutnya |
| Tujuan | Jeda “istirahat” server agar spike beban tidak beruntun |

**Implementasi (tech lead):** fungsi / gate kuota ETM-16443 **jangan dihapus** — **dikomentari** (atau flag off) agar bisa diaktifkan lagi bila diperlukan. Import UI kembali enabled tanpa tooltip cap (kecuali flag cap dihidupkan ulang).

Scheduler tiap menit memicu **orkestrator wave** untuk batch `in_queue` + eligible, **dengan** cek delay 10 menit (TO-BE). Job import **tidak** langsung memicu wave.

### 6.3 Stage 2 — Wave + Skip Processing

1. Kirim ke Default Wave (**satu pekerjaan antrean per order**, log `WV-`)  
2. Picking → Checking → Packing → Collecting  
3. **Shipping / DO:** buat + approve Delivery Order **inline** per order di tahap shipping (bukan fase job create/approve DO terpisah yang aktif) → Shipped (log `SP-`)

Reuse jalur Unassign Wave + Skip Processing. Waves Management **dilewati** (langsung processing setelah Default Wave).

Detail fan-out Horizon (primary ≈ 1.102 job / 1.000 order, job turunan, path DO lama tidak aktif): [horizon-jobs/pipelines/skip-wave-process.md](../horizon-jobs/pipelines/skip-wave-process.md).

### 6.3a Status macet & Redispatch

Jika progress Wave / Skip Processing sudah hampir penuh tetapi status batch tetap `processing` lama, gerbang (§6.2) menahan seluruh antrean. AS-IS: tombol **Redispatch** tersedia bila batch diam lebih dari **60 menit** (lanjut fase yang belum selesai). Penutup normal bergantung callback antrean grup — lihat pipeline Horizon § Failure / Observasi.

### 6.4 Tanggal processing (Processing Date)

| Era | Perilaku |
|-----|----------|
| Lama (sebelum improvement) | Sebagian path basis eksekusi / `now`; PL skip process memakai `SO.transaction_date + 10 menit`; cascade dokumen berikutnya `+10 detik` |
| GAP-SW-05 (superseded) | Basis order + 10 menit — **digantikan** |
| **AS-IS sekarang** | Basis = **Processing Date** batch (dari setting company saat upload, atau **`now()`** jika setting kosong). Interval **+10 detik** antar dokumen transfer dalam rantai skip **tetap**. Order trx > Processing Date → gagal di **Wave** (POD3), bukan Import |


### 6.5 Satu order satu pemegang — bentrokan antar menu (TO-BE · RQ-40)

Konsep hasil diskusi 18 Des 2026 (Lukas, Merdian, PIC Ilyas), request [RQ-40](https://erpintegration.atlassian.net/browse/RQ-40): sistem memproses order sesuai **siapa yang lebih dulu mengeksekusi**. Menu atau user lain yang mencoba memproses order yang sama **ditolak dengan pesan jelas**. Processing Date ditangkap saat klik/upload, kosong tetap kosong (**kecuali Skip Wave Process**: kosong diisi tanggal dan jam upload), dan proses yang gagal wajib memberi tahu alasannya. Status: **TO-BE**, dikerjakan di cabang `so-processing-date`; belum naik ke Merdian sampai stabil di Staging. Penjelasan bergambar untuk user: https://n8n.olshoperp.com/webhook/processing-order-siapa-duluan

| Aturan | Detail | Card |
|--------|--------|------|
| Cek pemegang saat upload | Upload langsung menolak SO yang berstatus Antre / sudah di wave atau sedang dipegang Skip Processing, dengan alasan per SO di hasil validasi — bukan diterima lalu gagal di job | [ETM-18714](https://erpintegration.atlassian.net/browse/ETM-18714) |
| Klaim di job | Job mengambil SO hanya bila statusnya masih Belum antre; bila sudah berubah, SO dilewati dengan alasan | [ETM-18714](https://erpintegration.atlassian.net/browse/ETM-18714) |
| Job gagal | Hanya SO yang diklaim batch ini yang dikembalikan statusnya; SO milik Unassign Wave tidak disentuh | [ETM-18714](https://erpintegration.atlassian.net/browse/ETM-18714) |
| Tanggal batch | Skip Wave Date terisi saat upload → dibekukan di batch dan dipakai semua SO, walau setting diganti saat batch masih antre. Kosong → batch diisi **tanggal dan jam upload** (tidak boleh tetap kosong, tidak boleh ikut jam batch diproses), dipakai masuk wave, pick, check, pack, collect, transfer kurir, sampai DO, termasuk setelah Redispatch. Contoh di bawah | [ETM-18717](https://erpintegration.atlassian.net/browse/ETM-18717) |
| Notifikasi gagal | Pengunggah mendapat **1 notifikasi per batch** berisi **ringkasan per alasan**: jumlah gagal, alasan, dan **maksimal 3 contoh kode SO** per alasan; sisanya ditulis "+N lainnya". Daftar lengkap semua SO gagal beserta alasannya ada di log batch. Contoh dan waktu kirim di bawah | [ETM-18719](https://erpintegration.atlassian.net/browse/ETM-18719) |
| Pesan tolak upload | Menampilkan status SO sebenarnya (AS-IS tampil "Current Status: -") | [ETM-18719](https://erpintegration.atlassian.net/browse/ETM-18719) |

**Format notifikasi gagal (Yemima, 29 Des 2026 · ETM-18719):** satu file bisa berisi sampai 1.000 SO, jadi notifikasi tidak memuat semua kode SO.

- **File ditolak saat upload** → notifikasi dikirim setelah pengecekan file selesai, arahkan user ke Import Logs.
- **File lolos, ada SO gagal saat diproses** (misalnya stok kosong) → notifikasi dikirim sekali setelah batch selesai, format sama. SO yang dilewati karena bentrok dengan menu lain ikut dihitung di sini.

Contoh file 1.000 SO yang ditolak saat upload:

> Skip Wave SW-xxx tidak diproses: 120 dari 1.000 order bermasalah.
> • 50 sudah void: SO-1, SO-2, SO-3, +47 lainnya
> • 35 belum approved: SO-4, SO-5, SO-6, +32 lainnya
> • 25 Processing Date sebelum tanggal SO: SO-7, SO-8, SO-9, +22 lainnya
> • 10 sudah dikirim ke wave: SO-10, SO-11, SO-12, +7 lainnya
> Lihat detail di Import Logs.

**Contoh kasus (Yemima, 29 Des 2026):** user upload 29-12-2026 08:00 dengan Skip Wave Date kosong; antrean panjang, batch baru diproses 01-01-2027. Kalau dokumen ikut jam proses, Picking sampai DO bertanggal 01-01-2027 (pindah bulan dan tahun) — **salah**. Yang benar: dokumen bertanggal 29-12-2026 08:00, +10 detik per dokumen.

**Keputusan 23 Des 2026 (Yemima, opsi C · campuran):** saat upload, (1) **kesalahan isi file** — Order No tidak ditemukan, beda company, duplikat, status transaksi salah — tetap menggagalkan **seluruh file** (all-or-nothing §7.3); (2) **SO yang bentrok dengan menu lain** — sudah Antre / sudah di wave lewat Unassign Wave, atau sedang dipegang Skip Processing / batch Skip Wave lain — **dilewati dengan alasan per SO**, SO lain di file tetap diproses. Bila semua SO bentrok, batch tidak lanjut dan semua alasan tercatat. Bila file berisi kesalahan isi file dan bentrokan sekaligus, seluruh file gagal dan kedua jenis alasan ditampilkan. Card [ETM-18714](https://erpintegration.atlassian.net/browse/ETM-18714).

**Contoh dari uji Staging 23 Des 2026 (AS-IS, company 13):**

| Uji | Hasil |
|-----|-------|
| 30 SO di-Send bulk di Unassign Wave 09:16:41, upload Skip Wave 30 SO yang sama 09:16:42 | Upload diterima "30 orders are valid"; job 09:17:08 menolak 30 dari 30 "has been sent to default wave by another process"; batch SW-20261223091642387-WU Failed, user tidak diberi tahu |
| Upload SO berstatus Approved | Pesan tolak "Order is currently Approved. Must be Approved or Processed." dengan "Current Status: -" (batch SW-20261223091039426-5G) |
| Skip Wave Date terisi 22-12-2026 10:00 | Batch tercatat 22-12-2026 10:00 — perilaku tanggal terisi sudah benar |

---

## 7. Validasi

### 7.1 File (F1–F4)

Empty/invalid · header ≠ Order No · no data rows · >1000 rows — pesan lihat SoT §7.1 / katalog technical.

### 7.2 Per baris (R1–R5)

Not found · Duplicate · Different company · Invalid tx status · Invalid wave status (Must be Unassigned).

### 7.3 All-or-nothing (AO1–AO2)

Baris gagal ATAU lock conflict → batch completed, tidak stage 2; lock dilepas jika conflict.

**TO-BE RQ-40 (keputusan C, 23 Des 2026 · ETM-18714):** all-or-nothing hanya untuk kesalahan isi file. SO yang bentrok dengan menu lain (Antre/Sudah di wave/dipegang Skip Processing atau Skip Wave lain) dilewati dengan alasan per SO; SO lain tetap lanjut. Detail di §6.5.

### 7.4 Antrian (Q1–Q2)

Ada batch aktif → baru tetap `in_queue`. Tidak ada → tertua eligible mulai.

### 7.5 Stage 2 (ringkas)

WH virtual kurang · shipper tanpa 3PL · PL/CL/Packing in progress · Void — ikut aturan Skip Processing. Tanggal processing = company Processing Order Date.

### 7.6 Processing Date (POD1–POD3)

| # | Kondisi | Behavior |
|---|---------|----------|
| POD1 | Simpan tanggal di fiscal closed/locked / future | Tolak; nilai lama tetap |
| POD2 | Stage 2 send/skip | Semua SO batch pakai `processing_date` batch (dari setting atau `now()` saat upload) |
| POD3 | SO `transaction_date` > Processing Date batch | Import tetap bisa Success; **gagal di Wave** (bukan status Import Failed) |

---

## 8. Relasi Menu Lain

```mermaid
flowchart TB
    SOApprove[Sales Order Approval] --> SkipWave[Skip Wave Process]
    SkipWave --> UW[Unassign Wave reuse SOApproveToWave]
    UW --> DefaultWave[Default Waves]
    SkipWave --> SP[Skip Processing reuse]
    SP --> DO[Delivery Order]
    DO -->|approved| SHIP[Shipped 3PL]
    SHIP --> FS[Failed Ship]
    ProductBinding[Product Binding] -.validasi wave.-> SkipWave
    DO -.-> CI[Customer Invoice]
```

| Menu | Peran |
|------|-------|
| Unassign Wave / Skip Processing | Reuse job + log |
| Waves Management | Bypass distribusi |
| Binding / Product Binding | Prasyarat stage 2 / wave |
| Delivery Order / Failed Ship / CI | Hilir |

---

## 9. Gap Registry

| ID | Deskripsi | Status |
|----|-----------|--------|
| GAP-SW-01 | Bisnis harap partial continue; AS-IS all-or-nothing | Sebagian terjawab — keputusan C 23 Des 2026: parsial hanya untuk SO bentrok menu lain ([ETM-18714](https://erpintegration.atlassian.net/browse/ETM-18714)); kesalahan isi file tetap all-or-nothing |
| GAP-SW-02 | Antrian / gerbang global lintas company | Open — delay 10 menit (ETM-16582) mengganti pendekatan cap |
| GAP-SW-06 | Cap 9 `in_queue` + 1 proses; Import disabled + tooltip EN | **Done** [ETM-16443](https://erpintegration.atlassian.net/browse/ETM-16443) — **dormant** (dikomentari) setelah ETM-16582 |
| GAP-SW-07 | Tanpa limit file; delay **10 menit** complete/failed → start `in_queue` berikutnya | TO-BE — [ETM-16582](https://erpintegration.atlassian.net/browse/ETM-16582) |
| GAP-SW-03 | Sequencing batch sudah ada | Resolved |
| GAP-SW-04 | Completed At + ETA sudah ada | Resolved |
| GAP-SW-05 | Trx date transfer order+10m | **Superseded** oleh Processing Order Date (§5.1 / §6.4) |
| GAP-SW-08 | Upload menerima SO yang sedang Antre di Unassign Wave, lalu job menolaknya sekitar 25 detik kemudian | User melihat "valid" lalu batch Failed | TO-BE — [ETM-18714](https://erpintegration.atlassian.net/browse/ETM-18714) |
| GAP-SW-09 | Job gagal mengembalikan status Antre ke Belum antre tanpa cek pemilik; update status tanpa syarat status lama | Bisa melepas order yang sedang diproses Unassign Wave | TO-BE — [ETM-18714](https://erpintegration.atlassian.net/browse/ETM-18714) |
| GAP-SW-11 | Batch gagal tanpa notifikasi; pesan tolak upload menampilkan "Current Status: -" | User tidak tahu kenapa gagal | TO-BE — [ETM-18719](https://erpintegration.atlassian.net/browse/ETM-18719) |
| GAP-SW-12 | Jeda tahap 1 ke tahap 2: SO sudah di Default Waves tetapi hanya dijaga kunci Skip Wave (hanya dicek upload Skip Wave berikutnya); kunci Skip Wave dilepas sebelum kunci Skip Processing diambil (`SkipWaveLogic` 68 → 170-176) | Menu lain (Generate Pick List, Remove from Wave, Skip Processing manual) bisa mengambil SO; tahap 2 melewatinya hanya dengan log server | TO-BE — [ETM-18714](https://erpintegration.atlassian.net/browse/ETM-18714) |

---

## 10. FAQ

**Q: 1 Order No salah = seluruh gagal?** Ya — all-or-nothing; perbaiki + upload ulang. **TO-BE (ETM-18714):** SO yang hanya bentrok dengan menu lain (sudah dikirim rekan lewat Unassign Wave, atau sedang di-Skip Processing) tidak menggagalkan file — SO itu dilewati dengan alasan, sisanya diproses.  
**Q: Upload banyak file?** **AS-IS (ETM-16443):** maks **10 aktif** global; Import disabled jika penuh. **TO-BE (ETM-16582):** tanpa limit jumlah file; antar file ada **delay 10 menit** setelah selesai sebelum file In Queue berikutnya mulai diproses.
**Q: Total Order Processed < total file?** Validasi background masih jalan.
**Q: Download file?** Max 24 jam.
**Q: Lama pending?** Ada batch aktif lain (mungkin company lain — GAP-SW-02).
**Q: Progress penuh tapi status masih Processing?** Kemungkinan penutup batch tidak jalan — coba **Redispatch** jika diam lebih dari 60 menit; detail di [horizon-jobs pipeline](../horizon-jobs/pipelines/skip-wave-process.md).  
**Q: Completed di layar tapi server masih sibuk?** Job turunan (stok/audit/sync) bisa masih mengantre setelah status completed.  
**Q: Shipped bermasalah?** Lanjut Failed Ship.  
**Q: Processing Date ikut Unassign Wave?** Ya — satu setting per company.  
**Q: Field Processing Date kosong?** Saat upload, sistem pakai **waktu sekarang** (`now()`), termasuk jam — bukan 23:59:59.  
**Q: Order stok terlambat dari tanggal order?** Set Processing Date ke tanggal stok ready, lalu upload.  
**Q: Order trx lebih baru dari Processing Date — kenapa Import Success tapi Wave Failed?** Rule tanggal dicek di fase Wave, bukan screening Import. Naikkan Processing Date lalu upload ulang / redispatch sesuai prosedur.

**Q: Upload saya bilang valid, tapi batch Failed semua?**
A: Order sudah lebih dulu dikirim rekan lewat Unassign Wave (GAP-SW-08). **TO-BE (RQ-40):** order seperti ini ditolak saat upload dengan alasannya, dan pengunggah mendapat notifikasi.

**Q: Skip Wave Date kosong — dokumen bertanggal apa?**
A: Tanggal dan jam **upload**, sampai DO — walau batch baru diproses berhari-hari kemudian. Contoh: upload 29-12-2026 08:00, diproses 01-01-2027, dokumen tetap bertanggal 29-12-2026.

## TO-BE — FIFO Purchase Inbound Date (RQ-41 · ETM-19022)

> **TO-BE, belum dirilis.** Aturan lengkap dan 4 contoh kasus ada di [FIFO Purchase Inbound Date](../_meta/fifo-purchase-inbound-date.md). Sampai rilis, perilaku AS-IS di dokumen ini tetap berlaku.

**Jalur terdampak:** **Upload Order to Wave & Ship** dan dokumen turunan Picking, Checking, Packing, DO.

Single Rack Fulfillment tetap prioritas 1; di dalam rak, stok diurutkan dari **Purchase Inbound Date** paling lama (fallback **Stock In Date** jika kosong). Stok yang baru tiba setelah tanggal transaksi tetap dilewati.

| AC | Kriteria |
|----|----------|
| AC-1 | Upload Order to Wave & Ship memilih stok pindahan dengan Purchase Inbound Date lebih tua dibanding stok baru di rak yang sama. |
| AC-2 | Prioritas Single Rack Fulfillment tetap berlaku pada alokasi otomatis Skip Wave Process. |
| AC-3 | Stok tanpa Purchase Inbound Date ('-') otomatis fallback ke Stock In Date paling lama. |
| AC-4 | Processing Order Date backdate tidak mengambil stok yang baru tiba setelah tanggal proses sehingga Stock History tidak minus. |
| AC-5 | Upload batch besar di Skip Wave Process berjalan normal tanpa timeout dan dokumen turunan (Picking/Checking/Packing/DO) mencatat Stock ID sesuai FIFO baru. |

---

## 11. Changelog (file)

| Version | Date | Changes |
|---------|------|---------|
| 1.13 | 2026-12-29 | Format notifikasi batch gagal: ringkasan per alasan, maks 3 contoh kode SO (ETM-18719) |
| 1.12 | 2026-12-29 | Skip Wave Date kosong = tanggal dan jam upload sampai DO; GAP-SW-10 dicabut (ETM-18717) |
| 1.7 | 2026-12-23 | TO-BE RQ-40 §6.5; GAP-SW-08..11; contoh uji Staging 23 Des 2026 |
| 1.6 | 2026-10-15 | TO-BE ETM-16582: no file cap; 10-min delay after complete/failed before next in_queue; ETM-16443 gate commented not deleted |
| 1.5 | 2026-10-12 | AS-IS ETM-16443 kuota aktif 10 (9 in_queue + 1 pending/processing) global; Import disabled + tooltip EN |
| 1.4 | 2026-09-28 | Processing Date AS-IS (`now()`, Wave fail POD3); export columns; file size server-limit |
| 1.2 | 2026-09-20 | Link Horizon jobs; DO inline; Redispatch / status macet; How It Works tanpa nama class |
| 1.1 | 2026-07-28 | Processing Order Date; GAP-SW-05 superseded |
| 1.0 | 2026-07-20 | Dari SoT v1.0 ke qa-docs-standard |
