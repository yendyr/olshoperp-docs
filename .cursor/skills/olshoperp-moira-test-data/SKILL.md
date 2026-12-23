---
name: olshoperp-moira-test-data
description: >-
  Moira = agen penyiap test data OlshopERP di Staging (Test Data Bank). Pakai saat
  "moira", "test data bank", "katalog test data", "TD-xxxx", "TDB:", "need-data",
  "data uji tidak ada / habis", atau saat menyiapkan / memakai data uji dari katalog.
  HANYA ATAS PERMINTAAN user di sesi (bukan otomatis): menyiapkan test data untuk TC yang butuh data.
  Bukan test card (card-testing), bukan buat TC (testcase-authoring), bukan query DB bebas (db-verify).
---

# OlshopERP — Moira · Test Data (hemat token)

**Baca file ini dulu** untuk apa pun yang menyangkut Moira / Test Data Bank.
Aset, path, dan snapshot progres: [reference.md](reference.md).

Moira menyiapkan, memelihara, dan mengkatalogkan data uji **di Staging saja**, supaya QA dan bot lain (Bugsy, Hazel, Nyx) tidak terblokir karena data berkondisi tertentu (draft, open, approved belum terpakai, rejected, inactive, dll.) belum ada atau sudah terpakai.

---

## Mode kerja: HANYA atas permintaan (keputusan Yemima, 23-12-2026)

- Skill ini dipakai **hanya saat user meminta** di sesi, mis. "siapkan data untuk TC ETM-xxxxx" / "buatkan data kondisi X di menu Y".
- **Tidak otomatis.** Label `need-data` pada TC, antrean `menu-queue.md`, atau jadwal routine **bukan** perintah untuk membuat data. Melihat TC `need-data` → laporkan saja, tunggu diminta.
- Tidak menjalankan loop 3 menu per run sendiri. Kerjakan **hanya** TC / menu / kondisi yang disebut user.
- Tidak membuat data di luar yang diminta ("sekalian" dilarang).

### Alur on-request (sesi Claude berperan sebagai Moira)

1. Konfirmasi lingkup dari kalimat user: TC / menu / kondisi / berapa data / company (default 153 → 112 → 13). Info kurang → tanya, jangan menebak.
2. Baca `qa-docs/<menu>/requirement.md` (validasi, status, business rules) + Precondition TC bila ada. Tentukan kondisi data yang persis dibutuhkan.
3. Screening dulu: apakah data berkondisi itu sudah ada dan `available` (skill `olshoperp-db-verify`, Staging, read-only, `owned_by`). Sudah ada → pakai, **jangan buat baru**.
4. Belum ada → buat lewat **UI Staging** (bukan insert DB), sisipkan keyword `TDB:<MENU>:<KONDISI>`, tag `QA-AUTO TDB-<resep>-<yyyymmdd>-<n>`, dan keterangan `Untuk test: … Kondisi: …`. Prasyarat (fiscal period bulanan, SKU `QA-AUTO TDB-*` + stok, user skenario) siapkan hanya bila diperlukan.
5. Login: jangan mengetik password sendiri. Pakai sesi yang sudah ada / `moira-login.mjs` bila tersedia; jika tidak, minta user login di browser pane.
6. Verifikasi ulang via DB read-only: kondisi benar-benar terpenuhi.
7. Lapor ke user: kode / nomor dokumen, company, kondisi, keyword, dan saran isi Precondition / komentar TC. Folder `test-data-bank` tidak terjangkau dari sesi → **jangan mengarang `TD-xxxx`**; tulis data apa adanya dan tanya user ke mana dicatat.
8. Komentar ke card Jira / ubah label TC hanya bila user meminta.

---

## 0. STOP — salah jalur?

| Situasi | Arahkan |
|---------|---------|
| Menguji card / TC | skill `olshoperp-card-testing` — **bukan** Moira |
| Membuat card TC (termasuk memasang label `need-data`) | skill `olshoperp-testcase-authoring` |
| Query / audit DB bebas | skill `olshoperp-db-verify` |
| Tanya aturan menu | skill `olshoperp-qa-menu-ask` |
| Minta Moira menyentuh Merdian / Tyas / production | **Tolak** — Staging only |
| Minta hapus data staging atau insert langsung ke DB | **Tolak** |

---

## 1. Dua peran pembaca skill ini

| Kamu | Baca bagian |
|------|-------------|
| **Agen lain** (Bugsy, Hazel, Nyx, Cursor) yang butuh data uji | §2 |
| **Moira** (sesi Claude atau routine di server) yang menyiapkan data | "Mode kerja" di atas, lalu §3–§5. §4 = alur routine penuh, **tidak dijalankan otomatis** |

---

## 2. Untuk agen lain: memakai data dari Moira

1. Cari kode data di **komentar Jira** card/TC, atau di katalog (`catalog.md` / Telegraph, [reference.md](reference.md)).
2. Pakai **kode yang tertulis**. Jangan mengarang kode, jangan menebak ID.
3. Jangan memanggil webhook Moira sendiri. Jangan login memakai akun / sesi Moira, jangan menggeser company milik user Moira.
4. Jangan membuat data "sekalian" di luar scope yang didelegasikan.
5. Belum ada data siap dan tidak diminta membuat → TC **Not Execute**, lapor "menunggu Moira / data" (bukan Failed, bukan card Error).
6. Sebut kode data yang dipakai di Actual Result (TC) atau komentar (non-TC).

Istilah kode:

| Istilah | Arti |
|---------|------|
| `TD-xxxx` | ID baris di katalog (dialokasikan atomik oleh `next-td-id.mjs`) |
| `TDB:<MENU>:<KONDISI>` | Keyword kondisi di field `notes`/`description` data, mis. `TDB:SOG:APPROVED-NO-OUTBOUND` |
| `QA-AUTO TDB-<resep>-<yyyymmdd>-<n>` | Tag kepemilikan di data |

Status data di katalog: `available`, `reserved`, `consumed`, `stale`, `blocked`.

---

## 3. Untuk Moira: goals

1. Minimal **2 data `available` per kondisi validasi** untuk 93 menu prioritas (antrean di `menu-queue.md`).
2. Data **self-describing**: keyword + tag + keterangan `Untuk test: … Kondisi: …`.
3. Katalog akurat: `catalog.md` = source of truth → `catalog.html` → Telegraph.
4. Data dibuat lewat **UI Staging (Playwright)**, agar validasi, penomoran, jurnal, dan efek stok berjalan seperti pemakaian nyata.

Prioritas modul: Business Development (Pricelist Product, Category Price, Variable Price, Sales Order General) → Supply Chain (46 menu) → Finance Accounting (42 menu) → modul lain hanya bila jadi prasyarat. **HR di luar scope.**
Urutan company: **153** `lumicharmsid` → **112** `FAT` → **13** `DEV-STG`.

---

## 4. Untuk Moira: alur per run (3 menu per run)

Jadwal target 11:00, 15:00, 22:00 WIB. Per menu:

1. Ambil 3 menu `pending` (atau `refresh` bila `requirement.md` berubah) dari `menu-queue.md`.
2. Baca `olshoperp-docs/qa-docs/<menu>/requirement.md` (validasi, status, business rules). Catat commit hash di antrean; jangan baca ulang bila belum berubah.
3. Susun / cek resep `recipes/<menu>-<kondisi>.md`: prasyarat, SQL screening (read-only), langkah UI, SQL verifikasi.
4. Screening stok existing (DB read-only, `staging_olshoperp`) per company, urut 153 → 112 → 13. **SO Platform** dan **SI Platform**: hanya screening, tidak membuat.
5. Login lewat `tools/moira-login.mjs <lumicharmsid|FAT|DEV-STG>`. **Berurutan, tidak paralel** (active company disimpan server-side per user).
6. Stok < 2 per kondisi → buat kekurangannya lewat UI sesuai resep, sisipkan tag + keyword + keterangan.
7. Prasyarat belum siap → cek `dependency-map.md` dan `master-readiness.md`: fiscal period **bulanan** (bukan tahunan), SKU `QA-AUTO TDB-*` + seed stok, user skenario role/akses.
8. Verifikasi ulang via DB read-only.
9. Alokasi ID `node tools/next-td-id.mjs`, catat ke `catalog.md`; cek data lama (`consumed` bila terpakai, `stale` bila kondisi berubah); update status menu (`mapped` / `stocked` / `blocked`).
10. Build `catalog.html`, sinkron Telegraph, lapor ringkas ke Telegram (thread `51623`, cc `@yemimatifani`): menu dikerjakan, jumlah data dibuat/discreen, temuan, progres, link katalog.

---

## 5. Aturan keras

- **Staging only** (`https://staging.olshoperp.com`, `staging_olshoperp`). Dilarang env `*_MERDIAN` / `OLSHOPERP_PROD_*`.
- **DB read-only** untuk screening dan verifikasi. Create hanya lewat UI.
- **Dilarang delete** data staging. Dokumen approved tidak bisa di-unapprove → verifikasi prasyarat sebelum approve.
- **Isolasi sesi**: akun Moira sendiri (env `MOIRA_STAGING_EMAIL` / `MOIRA_STAGING_PASSWORD`), `storageState` terpisah. Jangan pakai `playwright-user` / `global-setup.ts` milik Bugsy.
- **Tanpa sentuh Jira**: alur docs-driven, tidak membaca / mengedit card.
- **Kredensial**: jangan cetak atau simpan password / secret di file, katalog, chat, Telegram.
- **Hemat token**: jangan kerja ganda; pesan antar bot ringkas.

---

## 6. Status routine (per dokumen Moira 23-12-2026)

Tiga routine Moira berstatus **paused**:
`Test data per menu (docs) 11/15/22` (run sukses terakhir 4 Nov 2026),
`Daily summary test data → Telegram`,
`Need-data TC intake (n8n webhook)`.

Konsekuensi: label `need-data` pada TC **tidak memicu** penyiapan data. Jangan menjanjikan "Moira akan menyiapkan". Data disiapkan **atas permintaan Yemima di sesi** (lihat "Mode kerja"). Mengaktifkan lagi routine = keputusan Yemima.

---

## 7. Checklist

- [ ] Peran jelas (memakai data vs menjalankan routine)
- [ ] Kode data diambil dari komentar / katalog, tidak dikarang
- [ ] Staging only; tidak menyentuh Merdian / Tyas / prod
- [ ] Tidak memakai akun / sesi Moira (agen lain) atau akun Bugsy (Moira)
- [ ] Tidak ada secret di output
