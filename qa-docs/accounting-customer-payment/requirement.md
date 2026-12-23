---
doc_type: requirement
menu: accounting-customer-payment
menu_name: "Account Receive"
version: 2.17
last_updated: 2026-12-23
owner: QA - Yemima
status: review
---

# Account Receive — Requirement Documentation

**Modul:** Accounting
**UI route:** `/accounting/customer-payment`
**Audience:** PM, Operations, QA, Support, Developer

**Related Improvement:** [ETM-16764](https://erpintegration.atlassian.net/browse/ETM-16764) (Done) · [ETM-17198](https://erpintegration.atlassian.net/browse/ETM-17198) (Done) · [ETM-16644](https://erpintegration.atlassian.net/browse/ETM-16644) (Done — Summary) · **[ETM-17298](https://erpintegration.atlassian.net/browse/ETM-17298)** (jam import 23:59:00) · **[ETM-17325](https://erpintegration.atlassian.net/browse/ETM-17325)** (autosave default Open) · **[ETM-17326](https://erpintegration.atlassian.net/browse/ETM-17326)** (audit log readable) · **[ETM-17477](https://erpintegration.atlassian.net/browse/ETM-17477)** (kunci SI Instant Settlement `deleting`) · **[ETM-18426](https://erpintegration.atlassian.net/browse/ETM-18426)** (Auto Clearing selisih &lt; Rp1)

## 0. Metadata & Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 2.17 | 2026-12-23 | QA - Yemima | **[ETM-18245](https://erpintegration.atlassian.net/browse/ETM-18245) (Done):** kolom **Acc Holder Name** di Receiving Destination + Advanced Filter (§4.4, §5.9.1) · **TO-BE [ETM-18678](https://erpintegration.atlassian.net/browse/ETM-18678) (QA Review, RQ-39):** store di header jurnal bila semua SI 1 store; >1 store atau campuran → konfirmasi, header kosong (§5.11.1); GAP-AR-10 Instant Settlement |
| 2.16 | 2026-12-16 | QA - Yemima | **[ETM-18426](https://erpintegration.atlassian.net/browse/ETM-18426):** Auto Clearing selisih pelunasan &lt; Rp1 per SI (import & manual); currency primary only; Cash Diff; penanda UI — §5.6.1 |
| 2.15 | 2026-11-19 | QA - Yemima | **AS-IS** [ETM-17477](https://erpintegration.atlassian.net/browse/ETM-17477): SI dari Instant Settlement `deleting`/soft-deleted tidak di Select Invoice / Available / Import / simpan detail (§5.8) |
| 2.14 | 2026-11-12 | QA - Yemima | **AS-IS** alur manual lengkap dari narasi QA: Datalist (§4.4), Create/autosave + Basic Info (§5.0), Detail / Available SI / Single Use (§5.9), Receiving Destination (§5.9.1); **GAP-AR-09 Closed** |
| 2.13 | 2026-11-11 | QA - Yemima | **AS-IS** validasi Approve AR lengkap (§6.4.1); jurnal Approve (§5.11); audit log gap + TO-BE readable (§5.12 / [ETM-17326](https://erpintegration.atlassian.net/browse/ETM-17326)); TO-BE autosave Open [ETM-17325](https://erpintegration.atlassian.net/browse/ETM-17325); Description Adjustment locked wajib ikut kode |
| 2.12 | 2026-11-11 | QA - Yemima | **AS-IS** §5.10 Adjustment form manual (COA child semua class; Debit/Credit contoh admin bank & pendapatan lebih bayar); copy Single Use modal → Receive wording (FE) |
| 2.11 | 2026-11-11 | QA - Yemima | **AS-IS sync:** GAP-AR-SUMMARY-01 / GAP-AR-CN-COA / GAP-AR-MEM-01 closed (ETM-16644, 16764, 17198 Done + kode selaras); klarifikasi GAP-AR-09 tetap Open (docs alur manual) |
| 2.10 | 2026-11-11 | QA - Yemima | **TO-BE** [ETM-17298](https://erpintegration.atlassian.net/browse/ETM-17298): jam import AR **23:59:00** (bukan 23:59:59) agar CN overpayment +10s = 23:59:10 hari yang sama; GAP-AR-03 dibuka kembali sebagai TO-BE; GAP-AR-08 closed — bukan gap, relates Instant Settlement saja |
| 2.9 | 2026-11-11 | QA - Yemima | **AS-IS locked:** GAP-AR-03 (jam 23:59:59) · GAP-AR-04 (matching Sheet 1 = Sheet 2 + Sheet 3) · GAP-AR-05 (class COA Adjustment) · GAP-AR-06 (katalog pesan §6) · GAP-AR-07 closed (copy/lock AR sudah benar di kode) |
| 2.8 | 2026-11-11 | QA - Yemima | **AS-IS locked:** GAP-AR-01 (heading template = file unduhan live) · GAP-AR-02 (CN overpayment terbentuk saat import, status Open) + aturan hapus CN vs Approve AR |
| 2.7 | 2026-11-09 | QA - Yemima | **TO-BE** [ETM-17198](https://erpintegration.atlassian.net/browse/ETM-17198): datalist AR — hilangkan opsi 100 entries (maks 50), optimasi query/eager load, tooltip TRX. REF tidak boros memori |
| 2.6 | 2026-11-09 | QA - Yemima | **AS-IS** [ETM-17102](https://erpintegration.atlassian.net/browse/ETM-17102): Select Invoice pada AR Draft/Open menambah baris Receiving Destination sebesar nilai invoice, dan section itu langsung menampilkan barisnya |
| 2.5 | 2026-11-04 | QA - Yemima | Daftar Account Receive menampilkan kolom Description per dokumen; bisa dicari dan diurut, dan ikut di file ekspor termasuk Receive per tanggal ([ETM-16991](https://erpintegration.atlassian.net/browse/ETM-16991)) |
| 2.4 | 2026-10-26 | QA - Yemima | Klarifikasi final ETM-16764: stamp COA = setting by asal CN (bukan historis jurnal CN) |
| 2.3 | 2026-10-22 | QA - Yemima | **TO-BE** [ETM-16764](https://erpintegration.atlassian.net/browse/ETM-16764): Payment Source CN stamp COA dari asal CN; GAP-AR-CN-COA |
| 2.2 | 2026-10-19 | QA - Yemima | **TO-BE** [ETM-16644](https://erpintegration.atlassian.net/browse/ETM-16644): Section Summary read-only setelah Adjustment (header currency; Credit=+/Debit=−; CN terpisah; Total orange jika ≠ 0) |
| 2.1 | 2026-09-01 | QA - Yemima | Relasi Instant Settlement: AR date/time dari SI + guard same calendar date (ETM-15701) |
| 2.0 | 2026-08-31 | QA - Yemima | Split dari SoT v1.0 — Import AR multi-sheet, validasi terverifikasi codebase, Gap Registry |
| 1.1 | 2026-06-26 | QA - Yemima | Test cases AR detail insert (single/bulk use, bulk select) — lihat test-cases/ |
| 1.0 | 2026-06-23 | QA - Yemima | Cross-reference Relasi Instant Settlement (Fase 1) |

## 1. Ringkasan Eksekutif

**Account Receive** (AR receipt) mencatat penerimaan pembayaran dari customer dan mengalokasikannya ke Sales Invoice yang masih outstanding. Satu dokumen AR bisa melunasi banyak invoice.

Dokumen AR lahir dari tiga jalur: **input manual** (§4.4 datalist, §5.0–5.9.1 create/edit), **Import multi-sheet** (§4–§5.1), dan generate otomatis saat Approve Instant Settlement (§5.8). Import & Instant Settlement lahir **Open**; create/autosave manual AS-IS masih **Draft** (TO-BE Open: ETM-17325). Jurnal terbentuk setelah **Approve**.

```mermaid
flowchart LR
    SI[Sales Invoice Approved] --> AR[Account Receive]
    BANK[Mutasi bank / Credit Note] --> AR
    AR --> APPROVE[Approve AR]
    APPROVE --> JOURNAL[Jurnal pelunasan piutang]
    APPROVE --> CN[Credit Note kelebihan bayar]
```

## 2. Prasyarat

| Prasyarat | Sumber | Catatan |
|---|---|---|
| Sales Invoice sudah Approved / Processed | Sales Invoice | Invoice Draft, Open, Rejected, atau Void ditolak saat import |
| Invoice masih punya outstanding | Sales Invoice | Outstanding nol berarti tidak bisa dibayar lagi |
| COA Cash/Bank aktif & terhubung ke Cash/Bank Account | Chart of Account + Cash/Bank Account | COA tanpa data bank dianggap tidak valid |
| Credit Note Approved (jika bayar pakai CN) | Credit Note | Perlu saldo outstanding yang cukup |
| Fiscal period terbuka pada tanggal transaksi | Fiscal Period | Divalidasi per baris mutasi saat import |
| Customer's Deposit COA terkonfigurasi | General Company / Store Binding | Wajib untuk pembayaran via CN dan auto-generate CN |
| Currency transaksi sama dengan primary currency | General Setting | Selain itu import ditolak |

## 3. Siklus Status

```mermaid
stateDiagram-v2
    [*] --> Draft: Create autosave (AS-IS)
    [*] --> Open: Import
    Draft --> Open: Ubah status
    Open --> Approved: Approve
    Open --> Rejected: Reject
    Approved --> Void: Void
    Rejected --> [*]
    Void --> [*]
```

| Status | Arti | Dampak ke outstanding invoice |
|---|---|---|
| Draft | Create/autosave manual (AS-IS) — belum siap approve | Belum mengunci alokasi seperti Open bila belum ada detail |
| Open | Siap review / Approve | Detail SI menambah prepared — outstanding ikut berkurang |
| Approved | Sudah disetujui, jurnal terbentuk + Approval Log | Pindah dari prepared ke processed |
| Rejected | Ditolak approver | Alokasi dilepas |
| Void | Dibatalkan setelah Approved | Alokasi dilepas |

**Tombol Approve/Reject** hanya muncul saat status **Open** (plus privilege).  
Hasil **import** selalu **Open**.  
**TO-BE [ETM-17325](https://erpintegration.atlassian.net/browse/ETM-17325):** create/autosave manual juga default **Open** (bukan Draft).

## 4. Form & Field — Template Import

Template diunduh dari menu dan berisi **3 sheet**. Sheet Bank Mutation dan Detail Account Receive wajib ada dan tidak boleh kosong; sheet Adjustment opsional.

### 4.1 Sheet "Bank Mutation"

Satu baris = satu dokumen AR yang akan dibentuk.

| Kolom | Wajib | Sumber | Validasi |
|---|---|---|---|
| Date | Ya | Input user | Divalidasi terhadap fiscal period; jam disimpan **23:59:59** (AS-IS). **TO-BE [ETM-17298](https://erpintegration.atlassian.net/browse/ETM-17298):** jam **23:59:00** supaya CN overpayment (+10 detik → 23:59:10) tetap di tanggal kalender yang sama |
| COA Bank Account | Ya | Chart of Account / Credit Note | Kode COA Cash/Bank aktif atau nomor Credit Note; tipe dideteksi otomatis |
| Amount | Ya | Input user | Angka positif; wajib sama dengan akumulasi Sheet 2 + Sheet 3 untuk baris yang sama |
| Description | Tidak | Input user | Kosong berarti deskripsi dibuat otomatis |

### 4.2 Sheet "Detail Account Receive"

Satu baris = satu Sales Invoice yang dilunasi.

| Kolom | Wajib | Sumber | Validasi |
|---|---|---|---|
| Sales Invoice No | Ya | Sales Invoice | Terdaftar, status Approved/Processed, currency primary |
| Invoice Paid Amount | Ya | Input user | Angka; tidak boleh melebihi outstanding invoice, kecuali Auto Clearing selisih &lt; Rp1 (§5.6.1) |
| Cash Bank Identification Row | Ya | Input user | Nomor baris Excel fisik di sheet Bank Mutation |

### 4.3 Sheet "Adjustment"

Satu baris = satu selisih antara dana masuk dan nilai invoice.

| Kolom | Wajib | Sumber | Validasi |
|---|---|---|---|
| Account Code | Ya | Chart of Account | Class Expense, Revenue, atau Other Revenue & Expenses — atau teks `CREDIT NOTE` |
| Debit | Salah satu | Input user | Tidak boleh diisi bersamaan dengan Credit |
| Credit | Salah satu | Input user | Tidak boleh diisi bersamaan dengan Debit |
| Description | Tidak | Input user | Kosong berarti deskripsi baris jurnal dibuat otomatis |
| Cash Bank Identification Row | Ya | Input user | Sama seperti Sheet 2 |

**Identification Row** adalah nomor baris Excel fisik di sheet Bank Mutation — bukan nomor urut data. Inilah pengikat yang menentukan invoice dan adjustment mana milik mutasi bank mana.

### 4.4 Datalist (UI manual)

**URL:** `/accounting/customer-payment`  
**Scope data:** hanya transaksi AR milik **company yang sedang login** (tidak menampilkan AR company lain).

**Fitur toolbar:** Global Search · Advanced Filter · Show Deleted Data · Column Show/Hide · Export · Import · Button **Create**.

| Kolom | Default visible | Isi |
|---|---|---|
| ID | Tidak | ID internal transaksi AR di OlshopERP |
| Trx Date | Tidak | Tanggal transaksi AR (header) |
| Trx Code \| Trx Date | Ya | Kode AR generate sistem + tanggal header yang diinput user |
| Customer | Ya | Nama **General Company** as customer, atau **Store platform** jika SI dari order platform |
| Trx Ref | Ya | Kode Sales Invoice yang dilunasi. Jika >1 SI: tampil `{kode SI}...(+N)` dengan **N = jumlah referensi SI** (contoh `...(+20)` bila ≥20). Hover menampilkan daftar kode SI |
| Curr | Ya | Currency header AR |
| Rate | Ya | Exchange rate header AR |
| Total Amount | Ya | Nilai **Piutang** dari section Summary (§6.5) |
| Trx Status | Ya | Draft / Open / Rejected / Approved / Void |
| Journal | Ya | Journal hasil Approve — **hanya terisi setelah AR Approved** |
| Description | Ya | Description header AR (cari & urut; ikut export termasuk **Receive per tanggal**) — [ETM-16991](https://erpintegration.atlassian.net/browse/ETM-16991) |
| Data Owner | Tidak | Nama internal company owner = company user saat create |

**Advanced Filter — Acc Holder Name** ([ETM-18245](https://erpintegration.atlassian.net/browse/ETM-18245) · Done): pilihan field **Acc Holder Name** menyaring AR berdasarkan nama pemilik rekening pada baris Receiving Destination dokumen itu.
| Created By \| Created At | Ya | User & waktu create |

| Action | Muncul bila |
|---|---|
| Edit | Status **bukan** Approved / Void |
| Show | Status Approved / Void |
| Delete | Status **bukan** Approved / Void |
| Approve / Reject | Status **Open** (+ privilege) |
| Void | Status **Approved** |
| Print | Semua status |

#### Pagination & performa (AS-IS · ETM-17198 Done)

| Aturan | Detail |
|--------|--------|
| Opsi panjang halaman | **10 / 20 / 50** — opsi **100** tidak tersedia |
| Load datalist | Eager load detail dibatasi; tidak boleh *Allowed memory size exhausted* pada volume settlement besar |
| Tooltip **TRX. REF** | Tidak me-load seluruh invoice detail berlebihan per baris |

Jika LocalStorage browser masih menyimpan length=100 dari versi lama, UI memaksa ke opsi yang valid (maks 50).

## 5. How It Works

### 5.0 Create / Edit manual — Basic Information

Create AR memakai **autosave berdasarkan last data** yang pernah tersimpan untuk user/company. Jika belum ada last data, autosave tidak jalan — user mengisi field wajib satu per satu hingga dokumen tersimpan; setelah itu autosave bisa dipakai.

| Field | Wajib | Aturan |
|---|---|---|
| Transaction Code | — | Generate sistem setelah dokumen tersimpan |
| Transaction Date | Ya | Default = hari ini **jika** fiscal period hari ini aktif. Jika fiscal period hari ini tidak aktif, autosave tidak jalan — user wajib pilih tanggal dalam fiscal period terbuka |
| Customer | Ya | Dua grouping: **General** (company yang recognize as customer) · **Platform** (master Store aktif) |
| Reference Doc | Tidak | Nomor referensi lain terkait transaksi |
| Transaction Currency | Ya | Default = primary currency master |
| Exchange Rate | Ya | Default **1**, editable |
| Description | Tidak | Freetext opsional |

**Status create/autosave (AS-IS):** **Draft**. Tombol Approve/Reject baru setelah status **Open**. **TO-BE [ETM-17325](https://erpintegration.atlassian.net/browse/ETM-17325):** default **Open**.

Halaman create/edit punya section: Basic Information · Detail Account Receive (§5.9) · Receiving Destination (§5.9.1) · Adjustment (§5.10) · Summary (§6.5) · Approval Log / Audit (§5.12).

### 5.1 Alur import

Import berjalan asynchronous lewat antrian, bertahap per sheet, dan baru menulis dokumen setelah seluruh file bersih.

```mermaid
flowchart LR
    UP[Upload file] --> SHEET[Cek sheet & heading]
    SHEET --> VAL[Validasi Sheet 1, 2, 3]
    VAL --> MATCH[Cek Amount Mismatch]
    MATCH --> GEN[Bentuk dokumen AR per baris mutasi]
```

Prinsip yang berlaku: **All-or-Nothing** (satu baris bermasalah membatalkan seluruh file), screening dulu baru proses, dan seluruh error dikumpulkan sekaligus supaya user tidak perlu upload berulang untuk menemukan error berikutnya.

### 5.2 Satu baris mutasi = satu dokumen AR

Pemisahan dokumen mengikuti baris mutasi, bukan kombinasi bank dan tanggal. Dua baris dengan bank dan tanggal yang sama tetap menghasilkan dua dokumen AR terpisah.

**Contoh.** Sheet 1 berisi baris 5 (BCA-001, 500.000, "Pelunasan Toko A"), baris 6 (BCA-001, 400.000, deskripsi kosong), baris 7 (Mandiri-002, 1.000.000, "Transfer Bulk"). Sheet 2 mengaitkan SI-001 ke baris 5; SI-002 (150.000) dan SI-003 (250.000) ke baris 6; SI-004 (600.000) dan SI-005 (400.000) ke baris 7. Hasilnya 3 dokumen AR berstatus Open — AR pertama melunasi SI-001 dengan deskripsi dari user, AR kedua melunasi SI-002 dan SI-003 dengan deskripsi otomatis, AR ketiga melunasi SI-004 dan SI-005.

Deskripsi otomatis berbentuk "Payment for {daftar nomor invoice}". Jika daftar nomor melebihi 120 karakter, deskripsi diringkas menjadi "Payment for {jumlah} invoices".

### 5.3 Dua sumber dana: Cash/Bank atau Credit Note

Kolom COA Bank Account menerima dua jenis input dan sistem mendeteksi sendiri tipenya: cocok dengan COA Cash/Bank aktif berarti pembayaran tunai atau transfer, cocok dengan nomor Credit Note berarti pembayaran memakai deposit customer. Jika satu input cocok dengan keduanya, file ditolak karena ambigu.

Pembayaran via Credit Note menuntut CN sudah Approved, saldo outstanding CN mencukupi, tanggal pembayaran tidak lebih awal dari tanggal CN, currency CN primary, dan customer invoice sama dengan pemilik CN.

**COA deposit CN (AS-IS · [ETM-16764](https://erpintegration.atlassian.net/browse/ETM-16764) Done):**

Saat Payment Source = Credit Note (UI / clearing / import), sistem **identifikasi asal CN** lalu baca COA dari **setting** (bukan menyalin COA dokumen/jurnal CN):

| Asal CN | Field setting |
|---------|---------------|
| Sales Return (billed) | **Deposit of Sales Return** |
| Regular (manual / overpay AR) | **Customer's Deposit** / store deposit |

Satu Account Receive boleh campur beberapa CN beda asal → baris GL boleh beda akun. Setting diganti setelah CN Approve → ikut setting saat consume. Detail: [Credit Note §6.7–6.8.1](../accounting-credit-note/requirement.md).

### 5.4 Adjustment — kelebihan dan kekurangan bayar

**Overpayment jadi Credit Note.** Dana masuk 550.000 untuk SI-001 senilai 500.000. Sheet 3 diisi Account Code `CREDIT NOTE`, kolom Credit 50.000. Sistem membentuk AR pelunasan SI-001 plus Credit Note baru senilai 50.000 atas nama customer invoice tersebut. CN itu terbentuk **saat import selesai** (bukan menunggu Approve AR), berstatus **Open**, dan tertaut ke dokumen AR sebagai referensi transaksi. Nilai CN dipotong dari grand total dan amount Cash/Bank dokumen AR.

**Overpayment ke akun pendapatan.** Sama seperti di atas, tapi Account Code diisi kode COA pendapatan — kelebihan langsung diakui ke akun itu tanpa membentuk CN.

**Underpayment.** Dana masuk 493.500 sedangkan SI-001 senilai 500.000. Sheet 3 diisi kode COA Expense dengan Debit 6.500. Jurnal mencatat Debit bank 493.500, Debit akun expense 6.500, Credit piutang 500.000 — pelunasan piutang tetap dicatat penuh sesuai nilai invoice.

Nilai grand total dokumen AR dihitung dari amount mutasi dikurangi nilai adjustment bertipe Credit Note.

**Hapus Credit Note hasil overpayment (AR masih Open).**

| Aturan | Perilaku |
|---|---|
| Hapus CN di menu Credit Note | Dokumen CN dihapus di level transaksi Credit Note (soft delete) — bukan sekadar lepas dari layar edit AR |
| Approve AR setelah CN itu dihapus | Ditolak. Pesan: `Approval Failed. Total receive is not balanced because the generated Credit Note has been deleted` |
| Buat ulang CN dari form edit AR | **Tidak bisa.** Section Adjustment hanya menerima COA Expense / Revenue / Other Revenue & Expenses. Teks `CREDIT NOTE` dan pembentukan dokumen CN hanya lewat **import** Sheet 3 |
| CN baru manual di menu Credit Note | Tidak menggantikan CN overpayment yang sudah dihapus untuk keperluan Approve AR ini — blokir tetap berlaku selama CN hasil generate yang soft-deleted masih tertaut ke AR tersebut |

Jalan keluar operasional: **restore** CN yang dihapus, atau batalkan/ulang alur AR + import (bukan regenerate dari Adjustment).

### 5.5 Matching amount

Per nomor baris pengikat (Identification Row): **Amount Sheet 1 = Σ Invoice Paid Amount (Sheet 2) + nilai Sheet 3**. Di Sheet 3, **Debit dihitung negatif**, **Credit dihitung positif** (termasuk baris `CREDIT NOTE`).

**Contoh.** Sheet 1 baris 5 Amount 550.000. Sheet 2: SI-001 bayar 500.000 (pengikat 5). Sheet 3: `CREDIT NOTE` Credit 50.000 (pengikat 5). Rumus: 500.000 + 50.000 = 550.000 → cocok. Tanpa Sheet 3, 500.000 ≠ 550.000 → Amount Mismatch.

Ketimpangan dilaporkan lengkap dengan nomor sheet dan baris yang timpang (pesan §6.4).

### 5.6 Outstanding check dengan akumulasi

Outstanding invoice sama dengan nilai grand total setelah VAT dikurangi jumlah prepared dan processed. Jika satu invoice muncul di beberapa baris dalam satu file, seluruh nilai bayarnya diakumulasikan lebih dulu sebelum dibandingkan ke outstanding — mencegah kelebihan bayar lolos karena dicek baris per baris. Pesan error menyebut adanya dokumen AR Draft atau Open yang masih menggantung bila memang ada.

Pengecualian selisih sangat kecil (&lt; Rp1) mengikuti **§5.6.1** — bukan ditolak sebagai *Paid amount exceeds…* dan bukan menyisakan sisa yang tidak pernah lunas.

### 5.6.1 Auto Clearing selisih hampir lunas (&lt; Rp1) — ETM-18426

Nominal sistem disimpan hingga 4 desimal; tampilan user biasanya 2 desimal. Pembagian bundle/platform/qty dapat membuat total SI meleset sangat kecil dari angka bulat. **Tidak** ada aturan pembulatan di sumber order. Selisih kecil diselesaikan di pelunasan AR lewat mekanisme **Clearing** yang sudah ada → akun **Cash Diff**.

**Definisi**

| Istilah | Arti |
|---------|------|
| Selisih | `sisa_tagihan_SI − total_bayar_untuk_SI` (setelah akumulasi baris SI yang sama pada import) |
| Hampir lunas | `0 < \|selisih\| < 1` (**tepat Rp1 tidak ikut**) |
| Arah | Dua arah: bayar sedikit di atas outstanding **atau** sedikit di bawah (sisa &lt; Rp1) |

**Syarat wajib Auto Clearing**

1. `0 < |selisih| < 1` per invoice.
2. Currency **header AR = primary** company **dan** currency **SI (detail) = primary**. Foreign–foreign atau beda currency → **aturan lama** (tanpa auto clearing).
3. Company **Cash Diff. COA** wajib terisi. Kosong → import/simpan **ditolak** dengan pesan jelas (konfigurasi Cash Diff).

**Berlaku di**

| Jalur | Perilaku |
|-------|----------|
| **Import AR** | Setelah akumulasi bayar per SI: jika syarat terpenuhi → auto clearing (`is_full_amount` / Clearing), SI lunas, selisih ke Cash Diff (Debit/Credit sesuai arah). Sheet 3 **tidak wajib** untuk kasus ini. Validasi keseimbangan Sheet 1 vs Sheet 2±3 **tetap memakai nilai bayar input user** (tidak diubah oleh auto clearing). |
| **Manual** | Single Use / Select Invoice / bulk: jika amount menghasilkan selisih &lt; Rp1 terhadap outstanding dengan syarat currency → Clearing otomatis; SI lunas. **Edit** amount sehingga `\|selisih\| ≥ 1` → Clearing otomatis **dilepas**. |

**UI detail AR**

- Tampilkan baris **CASH DIFF** + penanda bahwa ini **Auto clearing selisih &lt; Rp1**.
- Jurnal saat **Approve** mengikuti jurnal Clearing yang sudah ada (arah Cash Diff benar; jurnal seimbang).

**Contoh**

| Kasus | Outstanding SI | Bayar | Hasil |
|-------|----------------|-------|--------|
| Lebih bayar &lt; Rp1 | 139.499,9999 | 139.500 | Lolos; SI lunas; Cash Diff **Credit** 0,0001 |
| Kurang bayar &lt; Rp1 | 117.000,0002 | 117.000 | SI lunas; Cash Diff **Debit** 0,0002 |
| Selisih tepat 1 | — | — | **Tidak** auto clearing; pesan/aturan lama |
| Selisih 0,9999 | — | — | Auto clearing berlaku |
| Kurang bayar ≥ Rp1 tanpa Sheet 3 | — | — | Bayar sebagian / aturan lama (bukan auto clearing) |
| Header+SI USD/USD atau beda currency | — | — | Tidak auto clearing |

**Di luar scope card ini**

- Pembersihan data lama (SI Approved tersisa &lt; Rp1 di Tyas/Merdian) → card terpisah.
- Pembulatan di sumber order (SO/SI).
- Supplier Payment (AP).

| ID | Kriteria |
|----|----------|
| AR-AC-01 | Import: SI primary 139.499,9999 bayar 139.500 → lolos, SI lunas, Cash Diff Credit 0,0001 |
| AR-AC-02 | Import: SI primary 117.000,0002 bayar 117.000 → SI lunas, Cash Diff Debit 0,0002 |
| AR-AC-03 | Import: selisih tepat 1 → tidak auto clearing |
| AR-AC-04 | Import: selisih 0,9999 → auto clearing |
| AR-AC-05 | Import: multi-baris SI sama diakumulasi; auto clearing sekali |
| AR-AC-06 | Import: kurang bayar ≥ Rp1 tanpa Sheet 3 → perilaku lama |
| AR-AC-07 | Foreign–foreign / beda currency → tidak auto clearing |
| AR-AC-08 | Manual Single Use hampir lunas &lt; Rp1 → tersimpan Clearing tanpa error outstanding |
| AR-AC-09 | Edit amount Clearing otomatis jadi \|selisih\| ≥ 1 → Clearing dilepas |
| AR-AC-10 | Cash Diff. COA kosong → import/simpan ditolak pesan jelas |
| AR-AC-11 | Approve AR → jurnal seimbang; arah Cash Diff benar |
| AR-AC-12 | Matching Sheet 1 vs 2±3 tidak berubah (nilai bayar input) |
| AR-AC-13 | Detail AR tampil CASH DIFF + penanda auto clearing |

### 5.7 Satu proses import per waktu

Hanya boleh ada satu proses import AR berjalan. Upload kedua ditolak dengan pemberitahuan bahwa import sedang diproses sesi lain.

### 5.8 Relasi Instant Settlement

Saat user Approve batch Instant Settlement, sistem membentuk satu dokumen AR per settlement upload yang mengalokasikan pembayaran ke invoice hasil generate. Invoice yang sudah punya AR manual dilewati supaya tidak dobel (Smart AR). Store wajib punya Cash/Bank Receiving sebelum Approve settlement, dan fiscal period harus terbuka pada tanggal settlement.

**Tanggal & jam AR (ETM-15701):** semua Sales Invoice dalam batch wajib **same calendar date** (jam boleh beda). Jika campur tanggal → Approve Instant Settlement ditolak (tidak generate AR). Jika lolos: **tanggal AR** = tanggal SI; **jam AR** = waktu SI paling akhir di batch. Detail: [Instant Settlement §6.3 / V-23](../accounting-settlement-upload/requirement.md).

AR manual tidak ikut terhapus saat settlement di-Reject, dan justru memblokir Delete settlement bila terhubung ke invoice hasil upload. Detail alur bulk ada di [Instant Settlement](../accounting-settlement-upload/requirement.md).

**AS-IS — SI batch Instant Settlement sedang dihapus ([ETM-17477](https://erpintegration.atlassian.net/browse/ETM-17477) / IS V-19):**

| Pintu | Perilaku |
|-------|----------|
| **Select Invoice** / **Available Sales Invoice** | SI dari batch `progress = deleting` **tidak** muncul di daftar |
| Simpan / ubah detail / **Import** detail | Tolak SI batch `deleting` — *This invoice is being deleted via Instant Settlement {ST-…}.* Batch soft-deleted — *Invalid invoice, Instant Settlement {ST-…} has been deleted…* |
| SI dari batch Instant Settlement aktif | Tetap boleh dipilih / diimport |

### 5.9 Detail Account Receive (form manual)

Section Detail dipakai pada AR yang masih bisa diubah (**Draft** / **Open**).

#### 5.9.0 Cara memasukkan Sales Invoice

| Cara | Perilaku |
|---|---|
| **Select Invoice** (dropdown) | Memasukkan SI ke detail dengan **sisa outstanding penuh**. Sistem ikut menambah baris **Receiving Destination** Amount = nilai invoice (kas/bank tertaut SI). Section RD disegarkan tanpa reload halaman — [ETM-17102](https://erpintegration.atlassian.net/browse/ETM-17102) |
| **Available Sales Invoice** (modal) | Daftar SI eligible lebih detail; partial via **Single Use** atau bulk checkbox (full outstanding) |

**Kolom modal Available Sales Invoice**

| Kolom | Isi |
|---|---|
| Trx Code \| Trx Date | Kode & tanggal Sales Invoice |
| Trx Ref | Nomor Sales Order |
| Rate | Rate SI |
| Total | Total SI |
| Outstanding | Sisa SI setelah yang sudah terbayar (AR Approved) |
| Status | **Prepared** = nilai SI di AR belum Approved; **Processed** = nilai SI di AR sudah Approved |
| Created By \| Created At | Pembuat SI |
| Action | **Single Use** → modal partial amount |

**Single Use modal**

- Input amount dalam **currency header AR** (label dinamis, bukan hardcode IDR).
- **Allocate Full Amount (Clearing):** isi = seluruh remaining/outstanding SI (hingga desimal), dikonversi ke currency header bila beda.
- **Auto Clearing &lt; Rp1 (§5.6.1):** jika amount menghasilkan `0 < |selisih| < 1` dan currency header AR + SI = primary, sistem menerapkan Clearing otomatis (SI lunas; selisih ke Cash Diff) tanpa error *exceeds outstanding*. Edit amount hingga `|selisih| ≥ 1` → Clearing otomatis dilepas.
- Save → baris masuk ke Detail Account Receive.
- Copy UI memakai wording **Receive** (bukan Payment): judul *Use this to Receive Process*, Prepared/Processed to Receive, Amount to Receive, Receive/Header Exchange Rate — FE `SingleUseModal.vue` + `OutstandingCustomerInvoice.vue`.

**Bulk checkbox** di Available SI: default amount = **all outstanding** per SI terpilih; langsung masuk Detail.

**Tabel Detail di form AR**

| Kolom | Aturan |
|---|---|
| Trx Code | Kode Sales Invoice |
| Total Invoice | Total SI |
| Paid Amount | Inline edit; tidak boleh melebihi outstanding kecuali Auto Clearing §5.6.1 |
| Action Delete | Hapus baris SI dari detail → **prepared** SI dikembalikan (decrement); outstanding bergerak. **Receiving Destination tidak ikut terhapus otomatis** (AS-IS kode) — user hapus/sesuaikan RD manual bila perlu |
| Footer | SUM Paid Amount |

| ID | Kriteria |
|----|----------|
| AR-SEL-01 | Select Invoice pada AR Draft/Open memasukkan SI ke Detail |
| AR-SEL-02 | Receiving Destination mendapat baris Amount = nilai invoice (Select Invoice) |
| AR-SEL-03 | Baris RD tampil tanpa reload halaman |
| AR-DET-01 | Single Use partial / Allocate Full memasukkan SI ke Detail |
| AR-DET-02 | Bulk checkbox Available SI memakai full outstanding per SI |
| AR-DET-03 | Hapus Detail mengembalikan prepared SI |

### 5.9.1 Receiving Destination (form manual)

Section ini mencatat **ke mana uang diterima**: Cash/Bank dan/atau pelunasan memakai **Credit Note** (deposit customer).

**Kolom Acc Holder Name** ([ETM-18245](https://erpintegration.atlassian.net/browse/ETM-18245) · Done, request RQ-00950 mba Merdian):

| Aturan | Ketentuan |
|---|---|
| Posisi | Tepat setelah **Bank Account & Bank Name**, sebelum **GL Account** |
| Tampil | Default tampil, sebelum maupun sesudah Approve |
| Isi | Nama pemilik rekening dari master Cash/Bank perusahaan yang dipilih di baris itu |
| Kosong | Baris tanpa data bank (mis. Credit Note) atau nama kosong → `-` |
| Banyak baris | Tiap baris menampilkan nama pemilik rekening masing-masing |

#### Select Cash/Bank

Modal list master Cash/Bank **aktif**:

| Kolom | Isi |
|---|---|
| Type | Cash atau Bank |
| Label | Label name master Cash/Bank |
| Bank Name \| Acc Number | Dari master Cash/Bank |
| Balance | Dari jurnal pada COA yang terpasang di Cash/Bank itu: **Debit menambah**, **Credit mengurangi** balance |

#### Select Credit Note

Modal list CN yang sudah **difilter**:

- Customer = customer header AR  
- Currency = currency header AR (wajib sama)

| Kolom | Isi |
|---|---|
| Trx Code \| Trx Date | Kode & tanggal CN |
| Trx Ref | Referensi asal CN; `-` jika tidak ada |
| Curr / Rate | Currency & rate CN |
| Total Amount | Amount CN |
| Used Status | **Prepared** = dipakai di AR belum Approved; **Processed** = dipakai di AR sudah Approved |
| Remaining Balance | Total − (prepared + processed used) |
| Created By | User & waktu create CN |

Stamp COA saat pakai CN: §5.3 / ETM-16764 (SR → Deposit of Sales Return; regular → Customer's Deposit / store).

### 5.10 Adjustment pada form Create/Edit (manual)

Section **Adjustment** menyeimbangkan dokumen AR bila uang masuk (Receiving Destination) tidak sama dengan nilai piutang yang dilunasi (Detail), tanpa mengubah niat pelunasan penuh ke customer.

| Field | Wajib | Aturan |
|---|---|---|
| Account (COA) | Ya | Opsi select2: COA **aktif**, **bukan parent** (child/leaf saja), **semua class** (tidak dibatasi Expense/Revenue seperti Sheet import). COA yang sedang terkunci Cash Bank Reconcile Approved pada tanggal AR dikeluarkan dari daftar. Satu COA hanya boleh sekali per dokumen AR |
| Debit | Salah satu | Mata uang = currency header AR. Tidak boleh terisi bersamaan dengan Credit; nilai harus > 0 |
| Credit | Salah satu | Sama seperti Debit |
| Description | Ya | Freetext max 150 (wajib). Ikut ke deskripsi baris jurnal / GL |
| Save | — | Menambah baris ke tabel Adjustment |
| Delete baris | — | Menghapus baris Adjustment; grand total / Summary ikut berubah |

**Bukan** jalur pembentukan Credit Note overpayment — teks `CREDIT NOTE` hanya di **import** Sheet 3 (§5.4).

**Contoh Debit — biaya admin bank dipotong di transfer.** SI 1.000.000; uang masuk rekening 990.000 (10.000 admin bank). Detail Paid Amount = 1.000.000; Receiving Destination Cash/Bank = 990.000; Adjustment Debit 10.000 ke akun biaya admin bank. Piutang customer lunas penuh; 10.000 menjadi beban internal. Balance: 990.000 + 10.000 = 1.000.000.

**Contoh Credit — uang masuk lebih, diakui pendapatan (bukan deposit CN).** SI 1.000.000; transfer masuk 1.010.000 (kelebihan 10.000 mau diakui pendapatan, bukan Credit Note). Detail Paid Amount = 1.000.000; Receiving Destination = 1.010.000; Adjustment Credit 10.000 ke akun pendapatan / other income. Balance: 1.000.000 + 10.000 = 1.010.000.

Kolom tabel Adjustment: Account Code \| Account Name · Debit · Credit · Amount in {header currency} · Description · Action Delete.

### 5.11 Jurnal saat Approve Account Receive (AS-IS)

Setelah Approve lolos validasi (§6.4.1), sistem membentuk **satu Journal** lewat `customerPaymentAutoJournal`, lalu **auto-approve** journal tersebut.

| Aspek header Journal | Nilai |
|---|---|
| Tanggal | = tanggal transaksi AR |
| Description (header) | Jika ≤5 SI: `Payment for invoice(s) number: {kode SI, …}`. Jika >5 SI: `Payment for {N} invoices`. Tanpa detail: `Auto-Journal from {kode AR}` |
| Transaction reference | `transaction_reference_id` = id AR; class Payment; text **Payment from Customer**; URL edit AR (`/accounting/customer-payment/edit/{id}`) — **ya, journal mereferensikan dokumen AR** |
| Status akhir | **Approved** (auto) + baris Approval Log journal: Auto Approve by System |

| Sisi jurnal | COA yang dipakai |
|---|---|
| **Credit — Piutang** | Customer **General Company** → setting company **Account Receivable COA**. Customer **Store/platform** → COA AR di Store Binding, fallback Account Receivable COA company owner |
| **Debit — Cash/Bank** | `coa_id` baris Receiving Destination tipe Cash/Bank (dari master Cash/Bank yang dipilih) |
| **Debit — Credit Note (deposit)** | `coa_id` yang sudah di-stamp di baris deposit saat pakai CN (§5.3 / ETM-16764): CN dari Sales Return → **Deposit of Sales Return**; CN regular → **Customer's Deposit** / store deposit |
| **Debit/Credit — Adjustment** | COA yang diisi user di section Adjustment (+ deskripsi baris adjustment digabung ke desc detail) |
| Exchange Diff / Cash Diff | Setting company **Exchange Diff. COA** / **Cash Diff. COA** bila ada selisih kurs/kas pada detail |

Deskripsi baris detail default: `Auto-Journal from Payment from Customer: {kode AR}. Customer Name: {nama}`.

### 5.11.1 Store di header jurnal (TO-BE · [ETM-18678](https://erpintegration.atlassian.net/browse/ETM-18678) · QA Review)

Request RQ-39 (mba April, Finance; disetujui 22/12/2026). Store yang dicek = store pada **Sales Invoice** di detail AR. Satu AR = satu customer, jadi SI di dalamnya bisa dari store berbeda.

| Kondisi SI di AR | Saat Approve | Header jurnal |
|---|---|---|
| Semua SI store yang sama | Approve jalan seperti biasa, tanpa konfirmasi tambahan | **Diisi** store itu → tampil di Journal & General Ledger, terbaca di P&L store itu |
| SI dari >1 store | Konfirmasi muncul **setelah** dialog Approve biasa, sebelum status Approved | Kosong (walau user pilih Ya) |
| Sebagian SI punya store, sebagian tidak (contoh 2 SI Toko A + 1 SI tanpa store) | Konfirmasi yang sama muncul | Kosong |
| Semua SI tanpa store | Tanpa konfirmasi | Kosong |

| Aturan | Ketentuan |
|---|---|
| Tombol **Batal** | AR tidak jadi Approved, status tetap, jurnal tidak terbit |
| Tombol **Ya, Approve** | AR Approved, jurnal terbit, header store kosong → kolom Store GL kosong |
| Tempat konfirmasi | Semua tombol Approve AR: halaman detail, datalist, sidebar Approval |
| Approve banyak dokumen | Jika minimal 1 AR terpilih multi-store/campuran → konfirmasi dulu, berisi daftar kode AR terkait. Batal membatalkan seluruh proses Approve itu |
| Nilai jurnal | Tidak dipecah per store |

**Teks konfirmasi (approved copy):**

> **Ada lebih dari satu store**  
> Account Receive ini berisi Sales Invoice dari store yang berbeda. Kalau dilanjutkan, dokumen akan di-Approve dan jurnal tetap terbit.  
> Store yang tercatat: {nama store 1}, {nama store 2}  
> Karena store-nya lebih dari satu, store di header jurnal tidak diisi. Di General Ledger, kolom Store akan tampil kosong.  
> Lanjutkan Approve?  
> Tombol: **Batal** · **Ya, Approve**

**Di luar scope:** mengubah jurnal SI yang sudah terbit · memecah biaya AR per store · Credit Note / Debit Note · popup di Instant Settlement (lihat GAP-AR-10; aturan isi store header tetap berlaku di jalur itu).

### 5.12 Audit Log transaksi AR

**AS-IS:** Audit memakai jejak create/update/delete pada header Payment + relasi detail (detail SI, funds/deposits, adjustments, attachment). Identifier teknis sering menampilkan `coa_id` / `transaction_reference_id` (sebagian sudah di-transform ke teks COA).

**Gap (dari review UX):** banyak peristiwa kurang / terlalu teknis / terlalu lengkap saat edit satu section — user bingung.

**TO-BE [ETM-17326](https://erpintegration.atlassian.net/browse/ETM-17326)** (Qudum, High):

| Aturan | Ideal |
|---|---|
| Scope per peristiwa | Hanya field yang berubah di **section** yang diedit (Basic / Detail / Receiving Destination / Adjustment), bukan dump seluruh dokumen |
| Label | Nama UI (Customer, Paid Amount, Cash/Bank Label), bukan nama kolom DB / class PHP |
| Identifier baris | Kode SI / kode CN / Label Cash Bank / Account Code+Name — bukan hanya id numerik |
| Sembunyikan | `owned_by`, `is_all_company`, `status` flag internal, foreign amount mentah bila user input di header CCY, UUID/class morph |
| Wajib tercatat | Create header; ubah status Draft↔Open; tambah/ubah/hapus Detail, Receiving Destination, Adjustment; Approve / Reject / Void; Soft-delete dokumen |

Setelah Approve, **Approval Log** terpisah di halaman AR menampilkan riwayat Approve/Reject/Void (bukan menggantikan Audit Log).

## 6. Validasi

Format pesan: `Row {baris} at Sheet {nomor sheet}: {Kolom} {pesan}`. Nomor sheet mengikuti urutan sheet fisik di file.

### 6.1 Sheet Bank Mutation

| Kondisi | Pesan |
|---|---|
| Kolom wajib kosong | `Row X at Sheet 1: Date cannot be empty` (idem Amount, COA Bank Account) |
| Amount bukan angka | `Row X at Sheet 1: Amount must be a numeric value` |
| Amount nol atau negatif | `Row X at Sheet 1: Amount must be a positive numeric value` |
| Kode tidak cocok COA maupun CN | `Row X at Sheet 1: COA Bank Account {kode} is invalid` |
| Kode mengandung karakter tersembunyi | `Row X at Sheet 1: COA Bank Account {kode} contains invalid character` |
| Cocok COA sekaligus CN | `Row X at Sheet 1: COA Bank Account ambiguity detected: Input matches both a Bank COA and a Credit Note` |
| COA atau bank-nya nonaktif | `Row X at Sheet 1: COA Bank Account {kode} is inactive, Please reactivate it first` |
| Currency bukan primary | `Row X at Sheet 1: Multi-currency import not supported. Please use manual settlement.` |
| CN belum Approved | `Row X at Sheet 1: Credit Note {kode} is not approved` |
| Saldo CN kurang | `Row X at Sheet 1: Insufficient balance for Credit Note {kode}. Current Outstanding: {nilai}` |
| Tanggal bayar lebih awal dari tanggal CN | `Row X at Sheet 1: Payment date (…) cannot be earlier than Credit Note date (…) for {kode}` |
| Fiscal period tertutup | Pesan diteruskan apa adanya dari validasi fiscal period |
| Deposit COA customer belum diatur | `Row X at Sheet 1: Please configure company "Customer's Deposit COA" in {nama}` (varian store: `Please configure store …`) |

### 6.2 Sheet Detail Account Receive

| Kondisi | Pesan |
|---|---|
| Sheet kosong | `Sheet 2 (Detail) is empty. Each bank mutation must have at least one invoice detail.` |
| Kolom wajib kosong | `Row X at Sheet 2: Sales Invoice No cannot be empty` (idem Invoice Paid Amount, Cash Bank Identification Row) |
| Invoice tidak ditemukan | `Row X at Sheet 2: Sales Invoice No {kode} not found. Please use System Invoice Number.` |
| Invoice belum Approved | `Row X at Sheet 2: Sales Invoice {kode} is not approved` |
| Invoice sudah Void | `Row X at Sheet 2: Sales Invoice {kode} has already been voided` |
| Invoice currency bukan primary | `Row X at Sheet 2: Multi-currency import not supported. Please use manual settlement.` |
| Nilai bayar melebihi outstanding | `Row X at Sheet 2: Paid amount exceeds the current outstanding for {kode}` — ditambah `(Reason: There is pending DRAFT/OPEN AR documents for {nilai})` bila ada. **Pengecualian:** Auto Clearing §5.6.1 (`0 < \|selisih\| < 1`, currency primary) → tidak error; SI lunas + Cash Diff |
| Nilai bayar melebihi outstanding CN | `Row X at Sheet 2: Paid Amount is greater than Credit Note Outstanding.` |
| Identification Row tidak ada di Sheet 1 | `Row X at Sheet 2: Identification Row {N} does not exist or refers to an empty row in Sheet 1` |
| Invoice beda customer dalam satu mutasi | `Row X at Sheet 2: unable to use invoices from different customers in a single bank mutation.` |
| Campur invoice sales platform dan sales order | `Row X at Sheet 2: unable to use invoices from sales platform and sales order in a single bank mutation.` |
| Customer invoice bukan pemilik CN | `Row X at Sheet 2: Invoice {kode} belongs to a different customer than Credit Note {kode CN}.` |
| Tanggal bayar lebih awal dari tanggal invoice | `Row X at Sheet 1: Payment date (…) cannot be earlier than Sales Invoice date (…) for {kode}` — dilaporkan pada baris mutasi |

### 6.3 Sheet Adjustment

| Kondisi | Pesan |
|---|---|
| Debit dan Credit terisi bersamaan | `Row X at Sheet 3: Cannot have both Debit and Credit values. Please fill only one.` |
| Debit dan Credit dua-duanya kosong | `Row X at Sheet 3: Credit or Debit cannot be empty` |
| Account Code kosong | `Row X at Sheet 3: Account Code cannot be empty` |
| COA tidak ditemukan | `Row X at Sheet 3: Account Code {kode} is invalid` |
| Class COA tidak diizinkan | `Row X at Sheet 3: Account Code {kode} is not allowed. Only Expense, Revenue or Other Revenue & Expenses COAs are permitted.` — varian pesan menambahkan `or "CREDIT NOTE"` saat nilai berada di posisi credit |
| COA nonaktif | `Row X at Sheet 3: Account Code {kode} is inactive.` |
| COA punya anak | `Row X at Sheet 3: Account Code {kode} is not allowed because it is a parent COA.` |
| `CREDIT NOTE` diisi di kolom Debit | `Row X at Sheet 3: Credit Note amount must be on Credit column.` |
| `CREDIT NOTE` tanpa detail invoice | `Row X at Sheet 3: Unable to generate Credit Note without any Receive detail.` |
| Identification Row tidak ada | `Row X at Sheet 3: Identification Row {N} does not exist or refers to an empty row in Sheet 1` |

### 6.4 Validasi tingkat file

| Kondisi | Pesan |
|---|---|
| Bukan file XLSX | `Uploaded file must be using XLSX format` |
| Struktur bukan template resmi | `Invalid file structure. Please use the official Excel template provided by the system.` |
| Sheet wajib hilang | `Template Error: Required sheet {nama} is not found. Please use the original template.` |
| Sheet wajib kosong | `Template Error: Required sheet {nama} is empty.` |
| Amount tidak cocok | `Amount Mismatch: Total at Sheet 1 Row X ({nilai}) does not match total in Sheet 2 and Sheet 3 ({nilai}).` |
| Import lain sedang berjalan | `Import Transaction for Account Receive is currently being processed by another session.` |

### 6.4.1 Approve dokumen AR

Prasyarat UI: status **Open** + privilege Approve. Urutan cek di backend (AS-IS):

| # | Kondisi | Pesan / efek |
|---|---|---|
| 1 | Approval detail import sedang berjalan untuk dokumen ini | `Updating process is in progress. Please wait a moment.` |
| 2 | Fiscal period tertutup / tidak valid untuk tanggal AR | Pesan dari `validate_fiscal_period` |
| 3 | COA Cash/Bank di Receiving Destination terkunci Cash Bank Reconcile Approved pada tanggal AR | Pesan dari `validate_cash_bank_reconcile_lock` |
| 4 | Status bukan Open / tidak `can_approve` | `This payment doesn't have any detail data.` *(copy generik — status/privilege)* |
| 5 | Ada CN overpayment soft-deleted yang masih tertaut ke AR ini | `Approval Failed. Total receive is not balanced because the generated Credit Note has been deleted` |
| 6 | Belum ada baris Detail **atau** belum ada Receiving Destination (Cash/Bank maupun Credit Note) | `Complete the receiving destination section to approve this transaction.` |
| 7 | Total Receiving Destination ≠ total Detail + Adjustment (rumus balance) | `Approval Failed. Total Payment Source must be equal to Total Payment Detail.` |
| 8 | Gagal membentuk / menyimpan jurnal (setting COA hilang, dll.) | Pesan dari JournalProcess (mis. `Please Configure Company/Store "Account Receivable COA" in: …`, Exchange Diff / Cash Diff belum dikonfigurasi) |

Lolos → status **Approved**, Approval Log terisi, outstanding SI: prepared ↓ processed ↑, jurnal Approved terbentuk (§5.11).

## 6.5 Section Summary (AS-IS · ETM-16644 Done)

Section **Summary** read-only di form **Show** dan **Edit**, posisi **setelah** accordion **Adjustment** (sebelum Approval Log / Audit).

**Card:** [ETM-16644](https://erpintegration.atlassian.net/browse/ETM-16644) Done · sibling AP [ETM-16643](https://erpintegration.atlassian.net/browse/ETM-16643) · TC terkait (ETM-16685–16689, 16715–16719) Done

### Aturan konversi & tampilan

| Rule | Nilai |
|------|-------|
| Currency & kurs | **Currency header** transaksi AR; rate = **header exchange rate** (bukan rate SI / CN sumber) |
| CN ikut kurs | CN as source maupun CN yang terbentuk dari AR ini → nilai Summary memakai rate header |
| Desimal | **2** digit |
| Editability | Read-only |
| Validasi baru | **Tidak** — balancing tetap di Approve |

### Baris & tanda (AR)

**Aturan tanda AR** (kebalikan AP untuk sisi jurnal): posisi jurnal **Credit** = penambah (**+**); posisi jurnal **Debit** = pengurang (**−**).

| Label | Sumber agregat | Tanda |
|-------|----------------|-------|
| **Piutang** | Σ alokasi Detail (SI) dikonversi ke currency header | **+** |
| **Cash / Bank** | Σ Payment Source / Receive tipe Cash/Bank | Biasanya Debit → **−** |
| **Credit Note** | Σ CN sebagai Payment Source **+** CN yang terbentuk dari dokumen AR ini (pisah dari Cash/Bank) | Sesuai jurnal: CN as source biasanya Debit → **−**; CN issued (Credit) → **+** |
| **Adj Debit** | Σ Adjustment Debit | **−** |
| **Adj Credit** | Σ Adjustment Credit | **+** |
| **Total** | Jumlah baris di atas | Ideal **0.00**; jika ≠ 0 → Total warna **warning orange** (tanpa block) |

### UI reference

```
[ Adjustment ]

┌─ Summary ──────────────────────────────┐
│  Piutang         {CCY}   xx,xxx.xx     │
│  Cash / Bank     {CCY}   -x,xxx.xx     │
│  Credit Note     {CCY}   ±x,xxx.xx     │
│  Adj Debit       {CCY}   -x,xxx.xx     │
│  Adj Credit      {CCY}   +x,xxx.xx     │
│  Total (bold)    {CCY}        0.00     │  ← orange if ≠ 0
└────────────────────────────────────────┘

[ Approval Log / Audit ]
```

---

## 7. Relasi Menu Lain

```mermaid
flowchart TB
    SI[Sales Invoice] --> AR[Account Receive]
    CN[Credit Note] --> AR
    AR --> CN2[Credit Note kelebihan bayar]
    SETTLE[Instant Settlement] --> AR
    COA[Chart of Account] --> AR
    BANK[Cash/Bank Account] --> AR
    FP[Fiscal Period] --> AR
```

| Menu | Relasi |
|---|---|
| [Sales Invoice](../accounting-customer-invoice/requirement.md) | Sumber piutang yang dilunasi; outstanding-nya jadi batas nilai bayar |
| [Credit Note](../accounting-credit-note/requirement.md) | Bisa jadi sumber dana pembayaran, sekaligus bisa terbentuk dari kelebihan bayar |
| [Instant Settlement](../accounting-settlement-upload/requirement.md) | Approve settlement membentuk dokumen AR otomatis |
| [Chart of Account](../accounting-chart-of-account/requirement.md) | Sumber COA bank dan COA adjustment beserta aturan class-nya |
| [Cash/Bank Account](../accounting-company-detail-bank/requirement.md) | COA bank wajib terhubung ke data bank yang aktif |
| [Fiscal Period](../accounting-fiscal-period/requirement.md) | Menentukan tanggal transaksi boleh dipakai atau tidak |

## 8. Gap Registry

| ID | Deskripsi | Type | Dampak | Status |
|---|---|---|---|---|
| GAP-AR-01 | Nama kolom template Excel import. Raw memakai "Payment Source" / "Identification Row" / kolom Currency; template live memakai "COA Bank Account" / "Cash Bank Identification Row" tanpa Currency (§4). | Contradiction | TC/panduan pakai nama raw gagal di file unduhan | **Closed — Locked AS-IS** (Yemima 2026-11-11): ikut heading file template existing |
| GAP-AR-02 | Waktu pembentukan CN overpayment. Raw: setelah Approve AR. Live: saat import selesai, status Open, tertaut AR. Hapus CN → Approve AR ditolak; tidak bisa regenerate dari edit AR (§5.4, §6.4.1). | Contradiction | Expected TC overpayment + skenario hapus CN | **Closed — Locked AS-IS** (Yemima 2026-11-11): ikut codebase + aturan hapus CN didokumentasikan |
| GAP-AR-03 | Jam tanggal transaksi import. Live AS-IS: **23:59:59**; CN overpayment = AR + 10 detik → bisa loncat ke hari berikutnya. **TO-BE:** AR **23:59:00** → CN **23:59:10** hari yang sama. | Contradiction → Change | Fiscal period / tanggal CN vs AR | **Open — TO-BE** [ETM-17298](https://erpintegration.atlassian.net/browse/ETM-17298) (Yemima 2026-11-11; assignee Ahmad Dlomiri) |
| GAP-AR-04 | Matching amount. Raw: Sheet 1 vs Sheet 2 saja. Live: Sheet 1 = Sheet 2 + Sheet 3 (Debit −, Credit +) — §5.5. | Contradiction | File bertadjustment salah dinilai timpang jika ikut raw | **Closed — Locked AS-IS** (Yemima 2026-11-11) |
| GAP-AR-05 | Class COA Adjustment. Raw: Expense & Pendapatan saja. Live: Expense, Revenue, Other Revenue & Expenses; tolak parent & nonaktif; plus teks `CREDIT NOTE` — §4.3 / §6.3. | Contradiction | Batas uji negatif berbeda | **Closed — Locked AS-IS** (Yemima 2026-11-11) |
| GAP-AR-06 | Teks pesan error. Raw ≠ string kode. Katalog resmi = §6 (kode). | Contradiction | TC assert string raw fail | **Closed — Locked AS-IS** (Yemima 2026-11-11): TC/UG ikut §6 |
| GAP-AR-07 | Dulu: cache lock AR memakai penanda AP + pesan "Account Payment". **AS-IS sekarang:** cache `import/ar/{company}`; pesan & notifikasi menyebut Account Receive / Receive. | Missing Behavior | — | **Closed — Fixed** (sudah benar di kode; tidak perlu ubah copy lagi) |
| GAP-AR-08 | Raw §7 (Smart Settlement / Failed Ship / Hard Delete) milik Instant Settlement — bukan gap perilaku AR. Cukup **relates** lewat §5.8; detail di docs Instant Settlement. | N/A (salah klasifikasi) | — | **Closed — Bukan gap** (Yemima 2026-11-11): relates Instant Settlement saja |
| GAP-AR-09 | Alur **manual** (datalist, create/autosave, Basic Info, Detail / Available SI / Single Use, Receiving Destination, Adjustment, Approve/jurnal/Summary) belum tertulis lengkap — SoT awal fokusat Import. | Missing Behavior (docs) | TC/manual tanpa acuan | **Closed — AS-IS** (Yemima 2026-11-12): narasi QA masuk §4.4, §5.0, §5.9–5.9.1 (+ §5.10–5.12 / §6.4.1 / §6.5 sudah ada). Bulk approve datalist = aksi Approve per baris status Open; detail bulk-approve multi-select belum dipaket terpisah |
| GAP-AR-SUMMARY-01 | Section Summary setelah Adjustment | Ada di UI (Show/Edit); aturan §6.5 | — | **Closed — AS-IS** [ETM-16644](https://erpintegration.atlassian.net/browse/ETM-16644) Done |
| GAP-AR-CN-COA | CN Payment Source COA = setting by asal CN | SR → Deposit of Sales Return; regular → Customer's Deposit / store | — | **Closed — AS-IS** [ETM-16764](https://erpintegration.atlassian.net/browse/ETM-16764) Done |
| GAP-AR-MEM-01 | Datalist pagination & memori | Maks 50; load/tooltip hemat | — | **Closed — AS-IS** [ETM-17198](https://erpintegration.atlassian.net/browse/ETM-17198) Done |
| GAP-AR-10 | Approve Instant Settlement ikut meng-Approve AR dan menerbitkan jurnal AR. Aturan isi store header (§5.11.1) tetap berlaku, tapi **munculnya popup konfirmasi multi-store di menu Instant Settlement belum diputuskan** ([ETM-18678](https://erpintegration.atlassian.net/browse/ETM-18678) out of scope) | Pending Decision | User Instant Settlement tidak diberi tahu header store kosong | **Open** |

## 9. FAQ

**Bayar 139.500 untuk tagihan 139.499,9999 — ditolak atau lunas?** Lunas via Auto Clearing (§5.6.1) jika currency primary: SI lunas, selisih 0,0001 ke Cash Diff Credit. Selisih tepat Rp1 atau currency foreign/beda → aturan lama.

**Kenapa dua baris dengan bank dan tanggal sama jadi dua dokumen AR?** Karena pemisahan dokumen mengikuti baris mutasi bank, bukan kombinasi bank dan tanggal.

**Kenapa satu error kecil membatalkan seluruh file?** Prinsip All-or-Nothing dipakai supaya tidak ada file yang masuk separuh dan menyisakan pelunasan menggantung.

**Kolom deskripsi boleh dikosongkan?** Boleh. Sistem mengisi "Payment for" diikuti daftar nomor invoice, atau jumlah invoice bila daftarnya terlalu panjang.

**Kenapa invoice yang kelihatan belum dibayar ditolak karena melebihi outstanding?** Kemungkinan ada dokumen AR lain berstatus Draft atau Open yang sudah memesan sebagian nilainya. Pesan error menyebut nilai yang tertahan itu.

**Bisa bayar pakai deposit customer?** Bisa. Isi nomor Credit Note di kolom COA Bank Account, dengan syarat CN sudah Approved dan saldonya cukup.

**CN overpayment dari import sudah dihapus — kenapa Approve AR gagal?** Sistem mendeteksi CN generate yang soft-deleted masih tertaut ke AR itu dan menolak Approve. Restore CN tersebut, atau ulang alur AR; jangan harap bisa buat CN overpayment ulang dari section Adjustment di edit AR.

**Apa section Summary?** Ringkasan read-only setelah Adjustment: Piutang, Cash/Bank, Credit Note, Adj Debit/Credit, Total — semua dalam currency header. Total ideal 0; jika ≠ 0 teks Total berwarna orange (info saja). Lihat §6.5.

**Setelah Select Invoice, apa yang harus muncul di Receiving Destination?** Baris penerimaan dengan jumlah yang sama dengan tagihan yang baru masuk. Misalnya tagihan Rp105.000, Amount di Receiving Destination juga Rp105.000, tanpa memuat ulang halaman.

**Create manual pakai autosave?** Ya, berdasarkan last data. Belum ada last data → isi field wajib dulu (tanggal harus dalam fiscal period aktif). AS-IS status hasil create = Draft; TO-BE Open (ETM-17325).

**Hapus baris Detail SI — RD ikut hilang?** Tidak otomatis (AS-IS). Prepared SI dikembalikan; sesuaikan Receiving Destination manual jika perlu.

## Related Documents

| Doc | Path |
|-----|------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) |
| Technical | [technical.md](./technical.md) |
| User Guide | [user-guide.md](./user-guide.md) |
| Source of Truth | [_meta/sot/accounting-customer-payment-source-of-truth.md](../_meta/sot/accounting-customer-payment-source-of-truth.md) |
