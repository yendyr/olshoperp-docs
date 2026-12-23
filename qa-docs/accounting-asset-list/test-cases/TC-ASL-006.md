---
doc_type: e2e-test-case
tc_code: TC-ASL-006
menu: accounting-asset-list
menu_name: "Asset List"
test_type: happy
title: "DETAIL — Generate Depreciation Plan (preview), Save Plan, kunci setelah jurnal Approved"
summary: "Di detail aset, Generate Depreciation Plan memilih bulan mulai dan hari posting lalu menampilkan preview tanpa menyimpan. Save Plan menyimpan jadwal. Save ditolak jika total tidak pas. Setelah satu jurnal Approved, section hanya bisa dilihat."
status: draft
owner: QA - Cursor
last_updated: 2026-12-23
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
  - "Akun Depreciation dan Depreciation Accumulation terisi pada grup akun produk. Periode fiskal tanggal baris terbuka."
test_data:
  - "Contoh hitung: harga 48000, salvage 5 persen, 60 bulan, hari posting 1, masuk 2026-02-01, tiap baris 760."
steps:
  - "Buka /accounting/asset-list/{id} aset yang belum punya jadwal."
  - "Verifikasi section Depreciation Schedule terbuka, tombol Generate Depreciation Plan ada, dan tiga harga tampil."
  - "Klik Generate Depreciation Plan. Verifikasi kotak berisi Start Month & Year (terisi bulan tanggal masuk atau bulan berikutnya) dan Posting Day (terisi hari posting kategori)."
  - "Pilih bulan sebelum tanggal masuk. Verifikasi pesan merah dan tombol Generate mati."
  - "Kembalikan ke bulan yang valid, klik Generate. Verifikasi preview muncul dan muat ulang halaman membuat preview hilang (belum tersimpan)."
  - "Ulangi Generate. Verifikasi jumlah baris sama dengan Total Number of Depreciation kategori dan total nominal sama dengan harga dikurangi salvage."
  - "Verifikasi peringatan kuning Heads up tampil dan hanya tombol Save Plan (tanpa Reset Plan) yang ada."
  - "Ubah satu nominal supaya total tidak pas. Verifikasi alert Total mismatch dan Save Plan mati."
  - "Kembalikan nominal sampai total pas, klik Save Plan."
  - "Verifikasi baris terurut menurut tanggal, lencana capture date tampil, dan tombol Reset Plan muncul."
  - "Setelah cron atau data uji menautkan satu jurnal Approved, muat ulang detail."
  - "Verifikasi alert Plan is locked memuat kode jurnal, tanggal, dan teks Reset Plan are no longer available. Tanggal dan nominal tampil sebagai teks, Save Plan dan Reset Plan tidak ada, kode jurnal bisa dibuka."
  - "Verifikasi Unit Price di datalist tidak berkurang, Accumulated Depreciation bertambah, dan Price After Depreciation mengecil."
expected_result: |
  Generate hanya preview. Jadwal baru ada di database setelah Save Plan. Kartu rencana memakai salinan kategori dan hari posting yang dipilih. Save ditolak saat total tidak pas dan diterima saat total pas. Satu jurnal Approved membuat section read-only berupa teks dan menghilangkan Reset Plan. Harga beli di stok tidak berubah.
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
- Reset Plan diuji di TC-ASL-007.
- Kasus baris Cannot Post (periode tutup, lebih dari 6 bulan, akun kosong) dicakup di test case Jira card ETM-18349.
