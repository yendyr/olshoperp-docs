---
doc_type: requirement
menu: omni-skip-processing
menu_name: "Skip Processing"
version: 1.6
last_updated: 2026-12-24
owner: QA - Yemima
status: review
aliases: [skip processing, bulk skip processing, skip picking packing, skip processing log, processing date]
---

# Skip Processing — Requirement Documentation

**Modul:** SupplyChain / OmniChannel  
**Prefix:** `SP-` (Skip Processing gaps — jangan disamakan dengan System Product)  
**Audience:** PM, Warehouse Ops, QA  
**UI route:** `/omni/skip-processing`  
**SoT:** `omni-skip-processing-sot.md` v1.0 (19 Jul 2026)

Related: [Unassign Wave](../omni-unassign-wave/requirement.md) · [Skip Wave Process](../omni-skip-wave-process/requirement.md) · [Horizon Jobs — Skip Wave pipeline](../horizon-jobs/pipelines/skip-wave-process.md)

---

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.6 | 2026-12-24 | QA - Yemima | GAP-SP-09: Pick List bersama — SO lain cukup selesai picking, tercatat Picked dan dapat Checking List sendiri (keputusan user, ETM-18863) |
| 1.5 | 2026-12-23 | QA - Yemima | Daftar TC RQ-40 disesuaikan: TC Remove from Wave dibatalkan (catatan internal dev) |
| 1.4 | 2026-12-23 | QA - Yemima | TO-BE RQ-40: GAP-SP-08 Skip Processing manual menolak SO milik Skip Wave (ETM-18795) |
| 1.3 | 2026-12-23 | QA - Yemima | **TO-BE RQ-40**: §6.7 bentrokan dengan Generate Pick List / Remove from Wave, notifikasi saat berhenti, pesan klik bukan penolakan; tanggal (ETM-18697..18699); GAP-SP-04..07 · ETM-18720 |
| 1.2 | 2026-09-28 | QA - Yemima | Promote review; §6.5 trx date = Processing Date / `now()` (bukan SO+10m); Processing Date readonly di UI; cross-ref optim Sep 2026 |
| 1.0 | 2026-07-20 | QA - Yemima | Initial 5-file dari SoT v1.0 + verifikasi ProcessingService / jobs / locks |

---

## 1. Ringkasan Eksekutif

Skip Processing adalah **bulk action** yang mem-bypass pengerjaan manual Picking → Checking → Packing → Collecting untuk SO yang sudah **Send to Default Wave**, sampai **Delivery Order Approved** (status Shipped). Proses async di background; audit log per SO per tahap; retry dari posisi terakhir tanpa mengulang dari awal.

| Kebutuhan | Jawaban |
|-----------|---------|
| Bypass tahap manual gudang | Auto-advance pick→check→pack→collect→DO |
| Pantau batch | Skip Processing Logs + Skip Progress bar |
| Retry gagal | Retry per SO dari tahap terakhir sukses |
| Cegah dobel proses | Lock per SO (V2) |

### 1.1 Rantai proses

```mermaid
flowchart LR
    SO[SO Approved] --> UW[Send to Default Wave]
    UW --> SP[Skip Processing]
    SP --> AUTO[Auto Pick-Check-Pack-Collect]
    AUTO --> DO[Delivery Order Approved]
    DO --> SHIP[Shipped - WH 3PL]
```

---

## 2. Prasyarat

| Prasyarat | Sumber | Catatan |
|-----------|--------|---------|
| SO approved + `ready_to_process` | Sales Order | — |
| `unassign_wave_status = processed` | Unassign Wave / Skip Wave Process | Wajib — tanpa ini tidak muncul di list |
| WH virtual tree lengkap (wave/pick/check/pack/ship/3PL) | Warehouse Structure | Child kurang → generate tahap gagal |
| Shipper terikat gudang 3PL | Warehouse Binding 3PL | Wajib tahap Shipping DO |
| Bukan Void | Sales Order | Ditolak validasi awal |
| Tidak ada Pick/Check/Pack manual in progress | PL/CL/Packing List | V6 |

---

## 3. Siklus Status

```mermaid
stateDiagram-v2
    [*] --> Wave: Masuk Default Wave
    Wave --> Picking: Skip dijalankan
    Picking --> Checking: Approve otomatis
    Checking --> Packing: Approve otomatis
    Packing --> Collecting: Approve otomatis
    Collecting --> DOOpen: Attach DO
    DOOpen --> Shipped: DO Approved
    Shipped --> [*]
```

| Tahap | Kondisi | Editable manual? | Tombol Skip |
|-------|---------|------------------|-------------|
| Wave | Belum picking | N/A | Aktif |
| Pick / Check / Pack | Draft→approve otomatis | Tidak | Aktif jika belum selesai |
| Collecting | Approve saat attach DO | Tidak | Aktif jika belum DO |
| DO / Shipped | Final | Tidak | Hilang / Not Authorized |

SO yang sebagian sudah dikerjakan manual tetap bisa di-skip — sistem **resume** dari posisi terakhir (§6.1).

---

## 4. Datalist

**URL:** `/omni/skip-processing`

| Kolom | Default visible | Keterangan |
|-------|-----------------|------------|
| Checkbox | Ya | Bulk select |
| Trx Code \| Platform Order | Ya | — |
| Order Date | Ya | Kolom tambahan vs Order Process |
| Store \| Buyer | Ya | — |
| Status icon Pick/Check/Pack/Collect | Ya | Abu = draft/open; kuning/oranye = in progress; hijau = approved |
| Picking List Reference | Hidden | 1 SO bisa multi PL |
| Skip Progress | Ya | Progress bar % realtime (ganti Process Duration) |
| Action Skip Processing | Ya | Disabled / Not Authorized jika Shipped atau bukan company login |
| Kolom lain ≈ Order Process | — | Baseline belum lengkap — GAP-SP-03 |

**Fitur:** Bulk toolbar Skip Processing · Advanced Filter (default Data Owner = company login) · Export khusus Skip · Log Data (Skip Processing Logs) · Kartu status All/Pick/Check/Pack/Outbound/Shipping Ready/Complete (Complete placeholder) · **Processing Date** (readonly — shared setting Unassign Wave / Skip Wave; lihat §5) · **Tanpa** Broken Products / Log Get Resi.

---

## 5. Form & Field

Tidak ada form create/edit transaksi.

| Elemen | Catatan |
|--------|---------|
| **Processing Date** | Readonly di toolbar — nilai company dari Unassign Wave / Skip Wave. Dipakai jalur skip untuk tanggal dokumen/stok bila tidak ada snapshot batch Skip Wave |
| Advanced Filter — Data Owner | Default company login; bisa reset; skip tetap ditolak untuk company lain (V3) |
| Konfirmasi bulk | Tidak ada field tambahan; batch code `SP-{timestamp}-{urutan}` |

---

## 6. How It Works

### 6.1 Auto-advance (resume)

| Posisi terakhir | Tahap yang dijalankan |
|-----------------|----------------------|
| Baru di Wave | Pick → Check → Pack → Collect |
| Picking Approved | Check → Pack → Collect |
| Checking Open/Draft | Pack → Collect |
| Packing Open/Draft | Collect |
| Collecting Open/Draft/Approved | Lanjut DO |
| Sudah Shipped / selesai | Tidak ada aksi — “Completed atau tidak perlu proses lanjutan” |

### 6.2 Pergerakan stock

Tiap tahap = transfer antar lokasi virtual di bawah WH Process; stock pindah saat approve.

| Tahap | Asal → Tujuan | Approved saat |
|-------|---------------|---------------|
| Wave (prasyarat) | Rack/WH Process → virtual wave | Tampungan |
| Picking | wave → pick | Generate Checking |
| Checking | pick → check | Generate Packing |
| Packing | check → pack | Generate Collecting |
| Collecting | pack → ship | Attach DO |
| Shipping DO | ship → WH 3PL shipper | DO Approved |

Qty DO: `prepared_to_do` saat attach → `processed_to_do` saat approve shipping (bukan qty terpisah dari SO).

### 6.3 Skip Processing Log

Aggregate per batch: Batch Code · Total DO Processed (hidden) · Total SO Processed (semua submit) · Success (hanya mencapai **Shipped**) · Failed · Executed/Ended · Duration · By/Company.

Detail: Success (SO, DO link, stage, waktu) · Failed (messages, Retry) · All · DO Processed.

**Invariant:** `Total Processed = Success + Failed` — tiap SO submit punya minimal 1 log entry. Success ketat = hanya Shipped.

### 6.4 UI progress

Icon warna §4 · Skip Progress % realtime · 100% → auto-refresh icon hijau.

### 6.5 Tanggal processing (trx date dokumen)

| Sumber jalur | Basis tanggal dokumen skip |
|--------------|----------------------------|
| Dari **Skip Wave Process** | Snapshot `processing_date` batch Skip Wave |
| Dari menu **Skip Processing** (bulk list) | `ScmSetting.sales_order_processing_date`; jika **NULL**/kosong → **`now()`** |

Cascade antar dokumen berurutan dalam rantai skip: **+10 detik** (bukan SO trx + 10 menit — aturan lama superseded, sama seperti Skip Wave §6.4).

Docs lama yang menyebut “tanggal transaksi SO + 10 menit” **tidak berlaku** untuk path `is_skip_process`.

> **TO-BE (cabang `so-processing-date`):** Skip Processing punya Processing Date sendiri ([ETM-18364](https://erpintegration.atlassian.net/browse/ETM-18364)). Order yang sudah menyimpan Processing Date memakai tanggal itu; order tanpa tanggal memakai Processing Date Skip Processing atau jam proses, lalu tanggal itu disimpan ke order ([ETM-18698](https://erpintegration.atlassian.net/browse/ETM-18698)). Tanggal ditangkap saat tombol ditekan ([ETM-18699](https://erpintegration.atlassian.net/browse/ETM-18699)); tanggal lebih awal dari tanggal transaksi SO ditolak ([ETM-18697](https://erpintegration.atlassian.net/browse/ETM-18697)).

### 6.6 Proteksi klik ganda

Lock per SO begitu request diterima; klik ulang / user lain → pesan duplikat (V2).


### 6.7 Satu order satu pemegang — bentrokan antar menu (TO-BE · RQ-40)

Konsep hasil diskusi 18 Des 2026 (Lukas, Merdian, PIC Ilyas), request [RQ-40](https://erpintegration.atlassian.net/browse/RQ-40): sistem memproses order sesuai **siapa yang lebih dulu mengeksekusi**. Menu atau user lain yang mencoba memproses order yang sama **ditolak dengan pesan jelas**. Processing Date ditangkap saat klik/upload, kosong tetap kosong (**kecuali Skip Wave Process**: kosong diisi tanggal dan jam upload), dan proses yang gagal wajib memberi tahu alasannya. Status: **TO-BE**, dikerjakan di cabang `so-processing-date`; belum naik ke Merdian sampai stabil di Staging. Penjelasan bergambar untuk user: https://n8n.olshoperp.com/webhook/processing-order-siapa-duluan

| Aturan | Detail | Card |
|--------|--------|------|
| Kalah dari Pick List manual | SO yang PL-nya sudah dibuat lewat Generate Pick List manual → Skip Processing berhenti (log *At Skip Checking: Picking list created manually cannot be processed using skip processing.*). TO-BE: user pemicu mendapat notifikasi berisi kode SO + alasan | [ETM-18720](https://erpintegration.atlassian.net/browse/ETM-18720) |
| Kalah dari Remove from Wave | SO yang sudah dikeluarkan dari wave → AS-IS log *SO skipped because SO Completed or no further process needed.* (menyesatkan). TO-BE: alasan *SO sudah dikeluarkan dari wave* + notifikasi | [ETM-18720](https://erpintegration.atlassian.net/browse/ETM-18720) |
| Notifikasi saat berhenti | Saat batch selesai dengan SO berhenti: kode SO + alasan. Contoh: *Skip Processing SO-2001 dihentikan: Picking List sudah dibuat manual di Waves Management.* | [ETM-18720](https://erpintegration.atlassian.net/browse/ETM-18720) |
| Menu lain menghormati kunci Skip Processing | Generate Pick List manual, Remove from Wave, Send Unassign Wave, dan upload Skip Wave memeriksa kunci Skip Processing | [ETM-18715](https://erpintegration.atlassian.net/browse/ETM-18715) · [ETM-18713](https://erpintegration.atlassian.net/browse/ETM-18713) · [ETM-18714](https://erpintegration.atlassian.net/browse/ETM-18714) |

**Contoh dari uji Staging 23 Des 2026 (AS-IS, company 13):**

| Uji | Hasil |
|-----|-------|
| Generate Pick List manual + Skip Processing bersamaan, 10 SO (SO-5VGB50RJ dkk) | 10 dari 10 SO hanya punya 1 PL (data aman); Skip Processing berhenti di log, user tidak diberi tahu |
| Remove from Wave + Skip Processing bersamaan, 5 SO (SO-5VGB56FV sampai SO-5VGB5B64) | Remove menang 2 SO, Skip Processing menang 3 SO sampai DO; 0 dari 5 setengah jadi. 3 SO hasil Skip bertanggal mundur ke jam masuk wave 10:38, padahal Skip jalan 10:43 |

---

## 7. Validasi

### 7.1 Sebelum proses

| # | Kondisi | Pesan / behavior |
|---|---------|------------------|
| V1 | Tidak ada SO dipilih | No Sales Orders selected… |
| V2 | SO terkunci / duplicate | …prevented a duplicate processing attempt… |
| V3 | Company lain | …does not have permission to process skip orders |
| V4 | Belum stock mutation + wave belum processed | Redaksi mirip V3 — GAP-SP-02 |
| V5 | Void | …transaction status is Void |
| V6 | Pick/Check/Pack in progress | Skip not allowed while {tahap} is in progress |
| V7 | Collecting di DO multi-SO | Failed: Order grouped in {DO}… |
| V8 | Sudah selesai ship / gagal ship final | …no further process needed |
| V9 | Fatal | A fatal error occurred |

Accept request: “currently being processed. Please wait…” — ini pesan **diterima** (proses dimulai), bukan penolakan. TO-BE ETM-18720: diganti kalimat yang jelas, contoh *Skip Processing untuk 5 order sedang berjalan.*

### 7.2 Kegagalan di log

Gagal per tahap pick/check/pack/collect, create/approve DO, shipper tanpa 3PL, finalisasi terhenti.

### 7.3 Case lapangan sering

Belum send wave · WH virtual kurang · shipper tanpa 3PL · DO multi-order · manual in progress · klik ganda · deadlock (ada retry, bisa tetap failed).

---

## 8. Relasi Menu Lain

```mermaid
flowchart TB
    SO[Sales Order] --> UW[Unassign Wave]
    SkipWave[Skip Wave Process] --> UW
    UW --> WM[Waves Management]
    WM --> SP[Skip Processing]
    SP --> DO[Delivery Order]
    DO -->|approved| SHIP[Shipped 3PL]
    SHIP --> FS[Failed Ship]
    SP -.-> WHB[WH / Shipping / 3PL Binding]
    DO -.-> CI[Customer Invoice auto-approve draft]
```

| Menu | Peran |
|------|-------|
| Unassign Wave / Skip Wave Process | Hulu — `processed` wajib / entry alternatif |
| Waves Management | Distribusi sebelum picking |
| PL / CL / Packing List | Tahap yang di-auto |
| Delivery Order | Hilir sukses = DO Approved / Shipped |
| Binding 3PL | Prasyarat shipping |
| Customer Invoice | Auto-approve draft saat attach DO |
| Failed Ship | Eligible setelah Shipped |

---

## 9. Gap Registry

| ID | Deskripsi | Dampak | Status |
|----|-----------|--------|--------|
| GAP-SP-01 | Auto description “Auto-completed via Skip Processing…” belum dikonfirmasi di semua dokumen transfer/DO (AS-IS ada beberapa string approve) | Audit trail dokumen kurang jelas | Open |
| GAP-SP-02 | Pesan V3 vs V4 (company vs wave/stock) redaksi mirip — mapping belum eksplisit | QA salah uji skenario | Open |
| GAP-SP-03 | Baseline kolom datalist = Order Process belum terdokumentasi penuh | Section 4 belum 100% | Open |
| GAP-SP-04 | Skip Processing berhenti tanpa notifikasi; pesan klik terbaca seperti penolakan; SO yang dikeluarkan dari wave berlabel "SO Completed" | User mengira proses jalan / ditolak; alasan hanya di log | TO-BE — [ETM-18720](https://erpintegration.atlassian.net/browse/ETM-18720) |
| GAP-SP-05 | Processing Date dibaca saat tiap order diproses, bukan saat tombol ditekan | Satu klik menghasilkan dua tanggal bila setting diganti | Open — [ETM-18699](https://erpintegration.atlassian.net/browse/ETM-18699) |
| GAP-SP-06 | Processing Date tidak tersimpan ke order setelah Skip Processing | Kolom Processing Date order tetap kosong | Open — [ETM-18698](https://erpintegration.atlassian.net/browse/ETM-18698) |
| GAP-SP-07 | Processing Date lebih awal dari tanggal transaksi SO diterima | Dokumen gudang terbit bertanggal sebelum order | Open — [ETM-18697](https://erpintegration.atlassian.net/browse/ETM-18697) |
| GAP-SP-08 | Skip Processing manual tidak memeriksa kunci Skip Wave | SO file Skip Wave yang sudah di Default Waves bisa diambil Skip Processing manual sebelum tahap 2 Skip Wave | TO-BE — [ETM-18795](https://erpintegration.atlassian.net/browse/ETM-18795) |
| GAP-SP-09 | Skip Processing satu SO yang Pick List-nya dipakai bersama SO lain: PL di-approve utuh, tetapi hanya SO yang di-skip yang tercatat Picked dan mendapat Checking List | SO lain di PL itu berisiko nyangkut (stok sudah dipick, status bukan Picked, tanpa Checking List). Keputusan user 24 Des 2026: SO lain cukup selesai picking, lalu lanjut sendiri | TO-BE — [ETM-18863](https://erpintegration.atlassian.net/browse/ETM-18863) |

---

## 10. FAQ

**Q: SO tidak muncul?** Belum Send to Default Wave.  
**Q: Progress lama?** Normal; pantau Skip Progress %.  
**Q: Processed tapi bukan Success/Failed?** Seharusnya tidak — laporkan bug.  
**Q: Gagal padahal kelihatan OK?** Cek Messages di Failed log (in progress manual, DO multi-SO, 3PL binding).  
**Q: Beda Skip Wave Process?** Skip Wave = pintu upload/batch ke pipeline sama; menu ini = pilih SO yang sudah di Default Wave.  
**Q: Processing Date di menu ini?** Readonly — ubah di Unassign Wave atau Skip Wave Process.  
**Q: Warna icon?** Abu draft · kuning in progress · hijau approved.  
**Q: Retry?** Ya dari detail Failed — lanjut dari tahap terakhir sukses.

**Q: Setelah klik muncul "This order is currently being processed. Please wait…" — ditolak?**
A: Tidak. Itu tanda permintaan diterima dan proses dimulai (TO-BE: kalimat diganti, GAP-SP-04).

**Q: Skip Processing berhenti tanpa pemberitahuan?**
A: Biasanya kalah dari rekan yang lebih dulu membuat Pick List manual atau mengeluarkan order dari wave. Cek Skip Processing Log. **TO-BE (RQ-40):** notifikasi berisi kode SO + alasan.

---

## 11. Changelog (file)

| Version | Date | Changes |
|---------|------|---------|
| 1.3 | 2026-12-23 | TO-BE RQ-40 §6.7; pesan klik = diterima; GAP-SP-04..07; contoh uji Staging 23 Des 2026 |
| 1.2 | 2026-09-28 | Promote review; Processing Date / `now()` untuk trx skip; readonly UI; supersede SO+10m |
| 1.0 | 2026-07-20 | Dari SoT v1.0 ke qa-docs-standard |
