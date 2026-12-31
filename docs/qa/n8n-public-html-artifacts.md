# Public HTML Artifacts via `n8n.olshoperp.com` — Playbook & Registry

> **SoT:** `olshoperp/docs/qa/` (branch `dev`) — ubah di repo `olshoperp` dulu, lalu mirror ke `olshoperp-docs/docs/qa/`. Jangan edit mirror lebih dulu.


Panduan standar dan daftar resmi untuk menerbitkan **summary report / dashboard HTML** yang dapat diakses lewat **1 URL permanen** di domain `n8n.olshoperp.com` (pengganti hosting sementara seperti Litterbox yang kedaluwarsa 72 jam, URL selalu berubah, dan rawan *timeout*).

> **Alur end-to-end Request User & Routing Telegram:** lihat [`docs/qa/user-request-summary-e2e-flow.md`](./user-request-summary-e2e-flow.md).

---

## 1. Kapan Dipakai

Gunakan pola ini saat butuh membagikan laporan/ringkasan visual HTML ke end user atau manajemen yang:
- akan di-update berkala (user cukup **refresh URL yang sama**, tidak perlu ganti link),
- perlu bisa dibuka langsung di browser HP/desktop tanpa download file `.html` berulang kali.

**Jangan dipakai untuk:**
- data yang memuat kredensial, API token, password, atau PII sensitif (endpoint `GET` dapat dibuka siapa pun yang mengetahui URL-nya),
- dokumentasi menu canonical (tetap di `qa-docs/` & `/docs`).

---

## 2. Registry URL Aktif (Wajib Diperbarui Setiap Ada URL Baru / Perubahan)

| Public URL | Workflow n8n (Name & ID) | Konteks & Cakupan | Audience | Sumber File Lokal | Owner | Last Updated | Status |
|---|---|---|---|---|---|---|---|
| `https://n8n.olshoperp.com/webhook/outstanding-requests` | `OlshopERP \| Outstanding Requests Public Page` (`dc6omwU5DFezi3AF`) | Laporan progress Outstanding Requests: 19 request (10 sedang berjalan IT + 9 menunggu jawaban user); RQ-24 prioritas 1 belum siap dipakai. RQ-37 Released 22/12/2026. Nomor publik = key Jira RQ. Fitur halaman: kartu ringkas 3 angka, daftar isi (TOC) sticky, Summary Update Progress harian, section *Released hari ini* dinamis (tampil hanya pada tanggal rilis), umur request menunggu dinamis (bulan/hari), estimasi & realisasi per tahap Dev / Uji & fix (hari kerja, antre & jeda terpisah; estimasi per tahap belum ditetapkan, sementara tampil lama berjalan). Catatan meeting 07/12/2026: 7 topik, termasuk 3 pending requirement RQ-24 dengan ilustrasi (aset tidak tiba lengkap, import penerimaan, laporan In Transit). Catatan meeting 21/12/2026 Keboan (draft): P&amp;L PSAK 118 dan Cashflow menunggu format Finance; store Account Receive sudah RQ-39; Reset Plan aset sudah RQ-38. Data live: webhook request agent (`source: jira-rq`) + card Jira ETM. Halaman HTML adalah snapshot; sebelum dipakai, cocokkan dengan list RQ | End User, Manajemen (`@yendyrach`, `@Ilyasabdurrohim`), QA | `scratch/outstanding-requests-enduser.html` | Yemima | 2026-12-24 11:10 WIB *(live synced ke n8n `dc6omwU5DFezi3AF`; RQ-24 hasil uji 41 skenario: 28 lulus, 10 gagal, 3 belum selesai; ATS menghitung stok In Transit (ETM-18901) masuk daftar yang masih diperbaiki; RQ-25, 26, 40 disesuaikan)* | Active |
| `https://n8n.olshoperp.com/webhook/gap-analysis` <br>`https://n8n.olshoperp.com/webhook/gap-analysis/view/:slug` | `OlshopERP \| Outstanding Requests Public Page` (`dc6omwU5DFezi3AF` — cabang Hub dinamis) | **1-workflow Hub dinamis** untuk artifact pembahasan requirement, gap, & UI mockup per fitur: `/webhook/gap-analysis` (katalog) & `/webhook/gap-analysis/view/{slug}` (juga mendukung `?slug={slug}`). Membaca Drive `registry.json` (`1xybzoXnU2Eu4c7fcJk49ZihNLj-DY-qM`). Aktif: `store-adjustment-profit-loss-plan` (`RQ-00984`, 6 card Jira `ETM-18545..18550`), `asset-depreciation` (alur E2E, ilustrasi 4 metode, gap, & Jira `ETM-18344`, `ETM-18342`) & `asset-ui-ux-mockup` (mockup UI Asset Category, Asset List Detail, & Serialized Fix Asset) | End User, Manajemen, Dev, QA | Google Drive `1d6uHldX-B1PYJRvj9ta15WpDjOocOgzA` (`store-adjustment-profit-loss-plan.html`, `asset-depreciation.html`, `asset-ui-ux-mockup.html`) | Yemima | 2026-12-18 11:10 WIB | Active |
| `https://n8n.olshoperp.com/webhook/processing-order-siapa-duluan` | `OlshopERP \| Processing Order Siapa Duluan (End User) Public Page` (`lJCUnmwtqvf83YCb`) | Versi end user konsep processing order dari banyak menu & banyak user (hasil diskusi 18 Des 2026): siapa duluan dia yang proses, alur 2 pintu, Processing Date diisi vs kosong, tanggal dikunci saat klik, notifikasi gagal, 2 kolom baru Send Wave Logs, tanya jawab. Ilustrasi SVG, tanpa istilah kode. Pasangan teknis: `omni-order-entry-points-processing-date` | End User, Manajemen | `side-session-notes/.../konsep-pintu-proses-processing-date/processing-order-panduan-user.html` (lokal Yemima) | Yemima | 2026-12-29 11:15 WIB *(Skip Wave: tanggal kosong = jam upload, ETM-18717)* | Active |
| `https://n8n.olshoperp.com/webhook/omni-order-entry-points-processing-date` | `OlshopERP \| Omni Order Entry Points & Processing Date Public Page` (`4NQhYOQAC7hEXp7R`) | Konsep gabungan race condition lintas menu processing (Unassign Wave, Skip Wave Process, Skip Processing, Generate Pick List, Remove from Wave, PL/CL/PK) + aturan Processing Date ETM-18364: contoh kejadian langkah demi langkah per celah C1..C11, hasil uji Staging 23 Des (T1 0/33 dobel, T2 2/10 dobel -> ETM-18703, T3a 13/20 ikut tanggal baru -> ETM-18700), tabel realtime vs Processing Date, keputusan QA lead K1..K6, masukan dev P1/P2 (potensi gap, belum dijawab). Pelengkap slug hub `omni-processing-entry-points-rules`. Kitab teknis internal IT; versi end user = `processing-order-siapa-duluan` | Dev, QA (internal IT) | `side-session-notes/.../konsep-pintu-proses-processing-date/omni-order-entry-points-processing-date.html` (lokal Yemima) | Yemima | 2026-12-29 11:15 WIB *(Skip Wave: tanggal kosong = jam upload, ETM-18717)* | Active |
| `https://n8n.olshoperp.com/webhook/pricelist-bundle-bom-mockup` | `OlshopERP \| Pricelist Bundle BOM Mockup Public Page` (`mu7gufMw9hlU4geJ`) | UI Mockup interaktif Price List Auto-SUM Default Price & Margin Default Price untuk Header Bundle & Header BOM (simulasi datalist, breakdown 5 case, perbandingan template Excel lama vs baru, tab Log Pricelist flagging) | End User (`@Damayanti1510`), Manajemen, Lead Tech (`@yendyrach`), QA | `scratch/pricelist-bundle-bom-mockup.html` | Yemima | 2026-12-10 14:15 WIB | Active |
| `https://n8n.olshoperp.com/webhook/guides` <br>`https://n8n.olshoperp.com/webhook/guides/:slug` | `OlshopERP \| Interactive Guides Hub` (`z3GfOCa0pYiNMuvX`) | **1-workflow Hub dinamis** untuk seluruh Interactive User Guides (Supademo): `/webhook/guides` (katalog) & `/webhook/guides/{slug}` (player membaca Drive `registry.json` `1f-Kvl3GJm1u9ZitZ72HTcu3m-Sdo6oMY` + `{slug}-storyboard.json`; aktif 6 guide: `bulk-update-sales-order`, `supplychain-inventory-report`, `pricelist-sales-order-history`, `businessdevelopment-show-price`, `businessdevelopment-history-price`, `gate-user-warehouse-area`) | End User, Manajemen, QA | Google Drive `1Hiz69eiKqJnw4BzgRmD09RzvlulzAdKl` + `olshoperp/docs/qa-docs/_meta/interactive-guides/{slug}/storyboard.json` | Yemima | 2026-12-11 16:10 WIB | Active |
| `https://n8n.olshoperp.com/webhook/guide-inventory-report` | `OlshopERP \| Inventory Report Guide Public Page` (`IVzu2vopunCGdN2p`) | Panduan Penggunaan interaktif 8 langkah (kondisi awal kosong, Date Range maks. 31 hari, Warehouse wajib, fungsi tiap kolom Opening s/d Ending, Show zero stock, Advanced Filter, & Export Excel) untuk menu baru **Inventory Report** (`RQ-00973`) | End User (`@merdianyp`), Manajemen, QA | `scratch/guide-inventory-report.html` | Yemima | 2026-12-11 13:55 WIB | Active *(Legacy alias RQ-00973; guide baru wajib via Hub `z3GfOCa0pYiNMuvX`)* |
| `https://n8n.olshoperp.com/webhook/merdian-db-growth` | `OlshopERP \| Merdian DB Growth Public Page` (`VIYT9IsYIhfl0kuP`) | Dashboard investigasi grow DB Merdian 24/12/2026: grow datadir 2,333 GB/hari, audits 0,729 GB/hari, cleanup disk −61,831 GB, ukuran IBD/logis, insert audits 18–24 Des, 15 tabel terbesar, dump harian, proyeksi sisa disk 45,7 hari. Opsi Skenario A: cold 90 hari keluar DB, reclaim ≈ 29,9 GB, user baca audit &gt; 3 bulan via CSV di luar app. Snapshot HTML; format hero + kartu angka + TOC sticky seperti outstanding-requests | Dev, Manajemen (`@yendyrach`), internal IT | `scratch/merdian-db-growth.html` | Yendy | 2026-12-24 13:20 WIB | Active |
| `https://n8n.olshoperp.com/webhook/vps-capex-opex` | `OlshopERP \| VPS CAPEX OPEX Public Page` (`eojlnfJcuhTmaDsx`) | Perbandingan CAPEX+OPEX VPS vs server sendiri (colocation Surabaya / on-premise), snapshot 28/12/2026. Latar belakang: grow datadir Merdian 2,333 GB/hari = 69,990 GB/30 hari; disk Hostinger 400 GB. Baseline Hostinger dari API billing 28/12/2026: Tyas KVM 8 total_price Rp10.954.800 / 1 tahun, Merdian KVM 8 total_price Rp20.493.600 / 2 tahun, gabungan masa aktif Rp31.448.400; angka bulanan dan proyeksi 36 bulan tidak dipakai. Top 10 VPS sekitar 8 vCPU / RAM 24–32 GB + satu disk 2 TB di ID/MY/SG; referensi biaya DigitalOcean General Purpose 8/32 GB + volume 2.000 GiB Rp8.377.463/bln, total 36 bulan Rp301,6 jt; DigitalOcean Basic Premium AMD 8 vCPU / 32 GB + volume 2.000 GiB dicek 29/12/2026: $368 = Rp6.820.589/bln, 36 bulan Rp245.541.204, Geekbench 6 1.142 / 5.667; Basic Premium Intel $392 = Rp7.265.410/bln, Geekbench 6 778 / 3.822; disk database memakai volume shared, proksi baca 4K 7.162 IOPS, batas 7.500 IOPS; VPS termurah Vultr 8/32 GB + Performance Block Storage 2 TB Rp4.818.895/bln, chart batang performa CPU dan disk diurutkan dari yang terbaik, tabel rincian performa tertutup secara default dan bisa dibuka, verifikasi CPU Hostinger 28/12/2026: single-core Tyas memakai proksi Kuala Lumpur Geekbench 6 1.451, Merdian tidak masuk chart Geekbench 6 karena proksi terdekatnya Geekbench 7, multi-core 7.080 tetap proksi Frankfurt, disk Samsung 990 PRO 2 TB masuk chart tulis 4K antrean tinggi (SSD Tester Q32T16 791.564 IOPS), spek PC Ryzen 7 9700X 64 GB / 2 TB tanpa RAID, motherboard MSI X670E Gaming Plus WIFI dengan 4 slot NVMe minimal Gen4 x4, pendingin ARCTIC Liquid Freezer III 360 A-RGB, casing Corsair 3000D AIRFLOW, total PC Rp41.048.675, depresiasi PC Rp570.120,49/bulan dengan masa hidup 6 tahun dan nilai sisa Rp0, total biaya 36 bulan: VPS DO referensi 8/32 GB + volume 2 TB Rp301,6 jt, colo Surabaya Omadata quarter rack 10U + transit Rp203,8 jt, on-prem PC 2 TB + UPS Rp97,7 jt (Indibiz HSI Bisnis 150 Mbps Rp909.090 incl. PPN + sewa IP publik IPnesia Rp129.000/bln). Section ilustrasi topologi on-premise: tunnel WireGuard dari server Ubuntu ke IPnesia. Section umur storage setelah putusan: grow 2,333 GB/hari dari datadir 253,403 GB, 1 TB habis 0,88 tahun (9 Nov 2027), 2 TB habis 2,05 tahun (11 Jan 2029), 4 TB habis 4,40 tahun (18 Mei 2031). Kurs BI USD jual 18.534,21. Snapshot HTML, bukan penawaran vendor | Manajemen (`@yendyrach`), internal IT | `scratch/vps-capex-opex.html` | Yendy | 2026-12-29 16:45 WIB | Active |
| `https://n8n.olshoperp.com/webhook/onprem-pc-deploy` | `OlshopERP \| On-Prem PC Deploy Checklist Public Page` (`N4K1s4wdglopfKD9`) | Dashboard monitor checklist deploy server PC on-premise. 17 fase, 57 task, status 31/12/2026: 57 belum dimulai, 0 selesai. Status tersimpan di data table n8n `onprem_pc_deploy_checklist` (`VzB4R8PZJS07Y4o4`) dan bisa diubah siapa pun yang membuka URL. Fase: pengadaan, rakit, listrik/UPS, ruangan AC, Indibiz 150 Mbps untuk user dan jalur 300 Mbps isolated untuk server, MikroTik/IP lokal, uji bandwidth user lokal langsung ke server, IP publik IPnesia, tunnel WireGuard, akses internet, Ubuntu/disk 2 TB, uji speed download dan upload dari server, MariaDB, aplikasi, migrasi Hostinger, go-live, uji akses OlshopERP dari lokal. User lokal tetap membuka domain yang sama. MikroTik mengatur routing agar trafik dari kantor langsung ke server, dan trafik tidak boleh keluar dulu ke internet lalu masuk lagi ke server. Task suhu ruangan, bandwidth lokal, dan speed download/upload dari server baru bisa Selesai jika catatan berisi angka. Task bukti jalur domain lokal baru bisa Selesai jika catatan berisi bukti. | Manajemen (`@yendyrach`), internal IT | `scratch/onprem-pc-deploy.html` | Yendy | 2026-12-31 09:48 WIB | Active |
| `https://n8n.olshoperp.com/webhook/gl-merdian-check` | `OlshopERP \| GL Merdian Check Public Page` (`EKXSwEoDo1pQS4wu`) | Hasil cek General Ledger Merdian: balance Debit/Credit, jurnal manual dobel karena unggah ulang, akun toko minus, PPN Masukan, saldo semua COA. **Wajib password** (dicek di server: `GET` hanya form, `POST` baru mengirim laporan; minta kodenya ke Yemima, jangan ditulis di sini). Update isi: node `Respond HTML` saja, jangan ubah node password. Snapshot, belum dicocokkan dengan data pihak ketiga | Finance, QA, internal | `scratch/gl-merdian-check.html` (lokal Yemima, jangan di-commit) | Yemima | 2026-12-31 10:26 WIB | Active |

---

## 3. SOP Membuat Artifact URL Baru (2 Node n8n)

1. **Siapkan file HTML self-contained** (inline CSS/JS, tanpa dependency eksternal yang bisa putus) di `scratch/<nama-artifact>.html`.
2. **Cek bentrok expression n8n:** pastikan tidak ada string `{{` di dalam HTML (jika ada, escape atau ganti), karena n8n dapat menganggap `{{ ... }}` sebagai expression.
3. **Buat workflow baru** via MCP `user-n8n-olshoperp` (`n8n_create_workflow`) dengan konvensi nama:
   `OlshopERP | <Nama Laporan> Public Page`
   - **Node 1 (`Webhook`):** `n8n-nodes-base.webhook` (`typeVersion: 2`)
     - `httpMethod`: `GET`
     - `path`: `<slug-kebab-case-deskriptif>` (cek `n8n_list_workflows` dulu agar tidak bentrok)
     - `responseMode`: `responseNode`
   - **Node 2 (`Respond HTML`):** `n8n-nodes-base.respondToWebhook` (`typeVersion: 1.1`)
     - `respondWith`: `text`
     - `responseBody`: isi HTML (via MCP bisa langsung pakai `"$file:/absolute/path/to/file.html"`)
     - `options.responseCode`: `200`
     - `options.responseHeaders.entries`:
       - `Content-Type`: `text/html; charset=utf-8`
       - `Cache-Control`: `no-store, max-age=0` *(agar refresh selalu ambil versi terbaru)*
       - `X-Robots-Tag`: `noindex, nofollow` *(mencegah terindeks mesin pencari)*
   - **Workflow `settings`:**
     - `executionOrder`: `"v1"`
     - `saveDataSuccessExecution`: `"none"` *(wajib — agar page view tidak memenuhi history eksekusi n8n)*
     - `saveDataErrorExecution`: `"all"`
     - `timezone`: `"Asia/Jakarta"`
4. **Aktifkan workflow** (`n8n_update_partial_workflow` → `activateWorkflow`).
5. **Verifikasi live URL** dengan `curl -sS -D - https://n8n.olshoperp.com/webhook/<slug>` — pastikan `HTTP 200`, `content-type: text/html; charset=utf-8`, dan konten sesuai.
6. **Catat ke tabel Registry (§2)** di file ini (URL, Workflow ID, konteks, audience, sumber file lokal, tanggal update).

> **Khusus Interactive User Guide (Supademo):** **Jangan buat workflow n8n baru per menu.** Gunakan 1 Hub dinamis `OlshopERP | Interactive Guides Hub` (`z3GfOCa0pYiNMuvX`) dengan meng-upload `{slug}-storyboard.json` & screenshot ke Google Drive `1Hiz69eiKqJnw4BzgRmD09RzvlulzAdKl/{slug}/` lalu update `registry.json` (`1f-Kvl3GJm1u9ZitZ72HTcu3m-Sdo6oMY`). Panduan lengkap: `olshoperp/docs/qa-docs/_meta/interactive-guides/README.md`.

---

## 4. SOP Update Konten Artifact yang Sudah Ada

1. Perbarui file HTML lokal di `scratch/<nama-artifact>.html`.
2. Update node `Respond HTML` pada workflow terkait menggunakan `n8n_update_partial_workflow`:
   - `type`: `"updateNode"`
   - `nodeName`: `"Respond HTML"`
   - `updates`: `{ "parameters.responseBody": "$file:/absolute/path/to/file.html" }`
3. Verifikasi `curl` ke URL permanen untuk memastikan timestamp & konten baru sudah live.
4. Perbarui kolom **Last Updated** (dan konteks jika berubah) di tabel Registry (§2).

---

## 5. Penonaktifan / Arsip

Jika laporan sudah tidak relevan atau tidak boleh diakses lagi:
1. Nonaktifkan workflow via `n8n_update_partial_workflow` (`deactivateWorkflow`).
2. Ubah kolom **Status** di tabel Registry (§2) menjadi `Archived` beserta tanggalnya.
