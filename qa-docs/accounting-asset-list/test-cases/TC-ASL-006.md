---
doc_type: e2e-test-case
tc_code: TC-ASL-006
menu: accounting-asset-list
menu_name: "Asset List"
test_type: happy
title: "DETAIL — Generate jadwal, Save total pas, kunci setelah jurnal Approved"
summary: "Di detail aset, Generate membuat jadwal. Save ditolak jika total tidak pas. Setelah satu jurnal Approved, section hanya bisa dilihat."
status: draft
owner: QA - Cursor
last_updated: 2026-12-13
requirement_ref: "qa-docs/accounting-asset-list/requirement.md"
automated: false
automated_spec: null
execution_company:
  id: 153
  code: lumicharmsid
related_menus:
  - accounting-asset-category
preconditions:
  - "User login company lumicharmsid."
  - "Ada satu aset tetap yang belum punya jadwal, produknya punya Asset Category straight line, harga dan tanggal masuk terisi."
  - "Akun Depreciation dan Depreciation Accumulation terisi pada grup akun produk."
test_data:
  - "Contoh hitung: harga 48000, salvage 5 persen, 60 bulan, hari posting 1, masuk 2026-02-01, tiap baris 760."
steps:
  - "Buka /accounting/asset-list/{id} aset yang belum punya jadwal."
  - "Verifikasi section Depreciation Schedule terbuka dan tombol Generate ada."
  - "Klik Generate."
  - "Verifikasi jumlah baris sama dengan Total Number of Depreciation kategori, dan total nominal sama dengan harga dikurangi salvage."
  - "Ubah satu nominal supaya total tidak pas, lalu coba Save."
  - "Kembalikan nominal sampai total pas, lalu Save."
  - "Verifikasi baris terurut menurut tanggal."
  - "Setelah cron atau data uji menautkan satu jurnal Approved, muat ulang detail."
  - "Verifikasi tanggal dan nominal tidak bisa diubah, dan kode jurnal bisa dibuka."
expected_result: |
  Generate sekali. Save ditolak saat total tidak pas dan diterima saat total pas. Satu jurnal Approved membuat seluruh section read-only.
test_result:
  status: not_run
  environment: null
  log_summary: null
first_execution:
  at: null
  via: null
  jira: null
last_execution:
  at: null
  jira: null
  status: not_run
  via: null
---

# TC-ASL-006

## Catatan

- Belum ada spec Playwright. TC-ASL-004 tetap memeriksa empat section lama.
- Jurnal Draft tidak mengunci section. Hanya Approved.
