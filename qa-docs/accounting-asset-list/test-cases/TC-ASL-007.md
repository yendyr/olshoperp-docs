---
doc_type: e2e-test-case
tc_code: TC-ASL-007
menu: accounting-asset-list
menu_name: "Asset List"
test_type: happy
title: "DETAIL — Reset Plan sebelum ada jurnal, lalu terkunci setelah jurnal terbit"
summary: "Jadwal tersimpan yang belum punya jurnal bisa dihapus lewat Reset Plan dan dibuat ulang. Setelah ada jurnal tertaut, Reset Plan tidak tersedia dan server menolak."
status: draft
owner: QA - Cursor
last_updated: 2026-12-23
requirement_ref: "qa-docs/accounting-asset-list/requirement.md"
automated: false
automated_spec: null
execution_company:
  id: 153
  code: lumicharmsid
related_menus: []
preconditions:
  - "Aset tetap dengan jadwal tersimpan (TC-ASL-006 sampai Save Plan) dan belum ada baris yang tertaut jurnal."
  - "Satu aset lain dengan satu jurnal depresiasi Approved tertaut."
test_data:
  - "Contoh: jadwal 60 baris, hari posting 1. Setelah reset dibuat ulang dengan hari posting 15."
steps:
  - "Buka detail aset yang jadwalnya tersimpan dan belum punya jurnal. Verifikasi tombol Reset Plan (merah) dan Save Plan tampil."
  - "Klik Reset Plan. Verifikasi dialog Reset Depreciation Plan? berisi jumlah baris yang akan dihapus dan keterangan bahwa belum ada jurnal."
  - "Klik Cancel. Verifikasi jadwal tidak berubah."
  - "Klik Reset Plan lagi, lalu konfirmasi. Verifikasi pesan Depreciation plan has been reset., tabel jadwal kosong, dan tombol Generate Depreciation Plan muncul."
  - "Klik Generate Depreciation Plan dengan Posting Day 15, lalu Save Plan. Verifikasi jadwal baru tersimpan dengan hari posting 15 pada kartu rencana."
  - "Buka detail aset kedua (sudah ada jurnal Approved). Verifikasi tidak ada tombol Reset Plan."
  - "Kirim DELETE ke jadwal aset kedua lewat API uji. Verifikasi ditolak dengan pesan The plan can no longer be reset because a journal has been generated. dan baris jadwal tidak terhapus."
expected_result: |
  Reset Plan menghapus seluruh baris jadwal (permanen) hanya saat tidak ada baris yang tertaut jurnal, lalu Generate Depreciation Plan tersedia lagi. Setelah ada jurnal, tombol tidak tampil dan server menolak reset.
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

# TC-ASL-007

## Catatan

- Jurnal Draft yang tertaut ke baris jadwal juga menolak reset, walau jadwal belum terkunci.
- Belum ada spec Playwright.
