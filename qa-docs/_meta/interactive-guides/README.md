---
title: Interactive User Guides (Supademo-Style Player)
scope: cross-module (docs/qa-docs/_meta/interactive-guides)
status: active
last_updated: 2026-12-11
---

# Interactive User Guides — OlshopERP (n8n Dynamic Hub & `/guides`)

Sistem panduan fitur interaktif (mirip **Supademo**) berbasis **storyboard JSON + screenshot WebP** tanpa perlu render MP4 berat atau mengubah frontend SPA (`olshoperp-frontend`).

## Arsitektur Utama: 1-Workflow n8n Dynamic Hub (Zero-Deploy)

Untuk kebutuhan rilis cepat ke end-user (`thread 10810`), jalur utama menggunakan **1 workflow n8n dinamis** yang menyajikan semua panduan berdasarkan URL path:

| Komponen | Lokasi / Identifier | Peran |
|---|---|---|
| n8n Workflow Hub | `OlshopERP \| Interactive Guides Hub` (ID: `z3GfOCa0pYiNMuvX`) | 1 workflow untuk semua guide via `Webhook Catalog` (`path: guides`) & `Webhook Guide` (`webhookId: guides`, `path: :slug`) |
| Catalog Public URL | `https://n8n.olshoperp.com/webhook/guides` | Menampilkan semua panduan terdaftar di `registry.json` |
| Player Public URL | `https://n8n.olshoperp.com/webhook/guides/{slug}` *(juga mendukung `?slug={slug}`)* | Fetch `registry.json` -> fetch `{slug}-storyboard.json` server-side dari Drive -> render HTML player (`404` jika slug tidak terdaftar) |
| Google Drive Registry | `registry.json` (File ID: `1f-Kvl3GJm1u9ZitZ72HTcu3m-Sdo6oMY`) | Daftar slug aktif (`slug`, `title`, `module`, `summary`, `step_count`, `updated_at`, `storyboard_file_id`) di root folder `1Hiz69eiKqJnw4BzgRmD09RzvlulzAdKl` |
| Storyboard & Aset Drive | Subfolder `{slug}/` di `1Hiz69eiKqJnw4BzgRmD09RzvlulzAdKl` | Menyimpan `{slug}-storyboard.json` dan `{slug}-step-{N}.webp` (`anyoneWithLink`) |
| Mirror Git (SoT Repo) | `docs/qa-docs/_meta/interactive-guides/{slug}/storyboard.json` | Salinan JSON versi Git agar terdokumentasi di repo `olshoperp` dan siap dipakai route `/guides` |

> **Kenapa metode Hub + Google Drive dipilih sebagai default release:**
> 1. **Nol deploy server OlshopERP:** Tidak perlu menunggu deploy backend/FE untuk merilis atau merevisi panduan user.
> 2. **Nol workflow n8n baru per menu:** Menambah menu ke-3, ke-4, dst. cukup meng-upload file Drive dan meng-update `registry.json` in-place (URL langsung live).
> 3. **Legacy alias `RQ-00973`:** Workflow tunggal `IVzu2vopunCGdN2p` (`https://n8n.olshoperp.com/webhook/guide-inventory-report`) tetap dibiarkan aktif demi menjaga link yang sudah dikirim ke Telegram; **seluruh panduan baru wajib didaftarkan lewat Hub `z3GfOCa0pYiNMuvX`**.

## Arsitektur Sekunder: Laravel Native Route (`GET /guides`)

Repo `olshoperp` juga memiliki implementasi Laravel native sebagai mirror & pondasi integrasi `/docs` di masa depan:

| Komponen | Path | Peran |
|---|---|---|
| Konfigurasi | [`config/interactive-guides.php`](../../../../config/interactive-guides.php) | Base path folder storyboard & flag `INTERACTIVE_GUIDES_SIGNED` |
| Service | [`app/Services/QaDoc/InteractiveGuideService.php`](../../../../app/Services/QaDoc/InteractiveGuideService.php) | Scan katalog, parse `storyboard.json`, resolve URL eksternal (`https://`) atau asset lokal + anti path-traversal |
| Controller | [`app/Http/Controllers/InteractiveGuideController.php`](../../../../app/Http/Controllers/InteractiveGuideController.php) | `index`, `show`, `asset` (+ optional signed URL enforcement) |
| Web Routes | [`routes/web.php`](../../../../routes/web.php) | `GET /guides`, `GET /guides/{slug}`, `GET /guides/{slug}/assets/{file}` (`throttle:60,1`) |
| Blade Views | [`resources/views/guides/`](../../../../resources/views/guides/) | `index.blade.php` (katalog) & `show.blade.php` (player mandiri tanpa Vite/CDN) |
| Storyboard Data | `docs/qa-docs/_meta/interactive-guides/{slug}/storyboard.json` | Definisi langkah, teks callout, koordinat hotspot, dan URL screenshot |
| Feature Test | [`tests/Feature/Http/InteractiveGuideTest.php`](../../../../tests/Feature/Http/InteractiveGuideTest.php) | Verifikasi katalog, player, asset lokal/eksternal, 404 traversal, & signed URL |

### Prinsip Desain (Kenapa Minim Risiko)
1. **File-based murni:** Tidak memakai tabel database, migration, model, atau Horizon queue. Lokasi di bawah `_meta/interactive-guides/` sehingga tidak ikut ter-scan oleh `QaDocService` / `QaDocHubService` / `E2eTestCaseDocService`.
2. **Tanpa binary di Git repo:** Gambar screenshot disimpan di **Google Drive** (atau **AWS S3 / CDN**), bukan di-commit ke Git. Repo hanya menyimpan `storyboard.json` (~3–5 KB per guide).
3. **Tanpa dependensi Vite/CDN:** Player HTML (baik di n8n Hub maupun Blade view) memakai CSS & vanilla JS murni, sehingga aman di semua browser (desktop & mobile) dan tidak memicu `ViteException`.
4. **Octane & `clean-optimize` safe:** Tidak ada singleton stateful dan tidak ada closure route, sehingga aman dengan `php artisan config:cache`, `route:cache`, dan Laravel Octane.

---

## Konvensi Penyimpanan Screenshot & Registry di Google Drive

Semua aset gambar, JSON storyboard untuk Hub, dan `registry.json` disimpan di folder Drive bersama:
- **Root Folder ID:** `1Hiz69eiKqJnw4BzgRmD09RzvlulzAdKl` ([Google Drive Folder](https://drive.google.com/drive/folders/1Hiz69eiKqJnw4BzgRmD09RzvlulzAdKl))
- **Registry File ID:** `1f-Kvl3GJm1u9ZitZ72HTcu3m-Sdo6oMY` (`registry.json` di root folder)

Aturan struktur & penamaan agar rapi untuk banyak menu:
1. Buat **subfolder per menu slug**, sama persis dengan `{slug}` di `docs/qa-docs/_meta/interactive-guides/{slug}/` (contoh: `bulk-update-sales-order/`, `supplychain-inventory-report/`).
2. Upload screenshot dengan format `{slug}-step-{N}.webp` (quality ~85, ringan < 100 KB per gambar) ke dalam subfolder `{slug}/`.
3. Upload storyboard JSON untuk Hub ke subfolder `{slug}/` dengan nama `{slug}-storyboard.json` (permission folder/file readable via link), lalu catat File ID-nya.
4. Pastikan di dalam `storyboard.json` semua field `image` memakai format URL Google Drive:
   ```text
   https://lh3.googleusercontent.com/d/{FILE_ID}
   ```
   *(Player di n8n Hub dan `show.blade.php` sudah memasang `referrerpolicy="no-referrer"` pada `<img>` agar URL Google Drive tidak terblokir hotlink protection.)*
5. Daftarkan/update entry guide pada `registry.json` (`1f-Kvl3GJm1u9ZitZ72HTcu3m-Sdo6oMY`) dengan format:
   ```json
   {
     "updated_at": "2026-12-11",
     "guides": [
       {
         "slug": "supplychain-inventory-report",
         "title": "Cara Menggunakan Inventory Report",
         "module": "Supply Chain Management",
         "summary": "Ringkasan fitur...",
         "step_count": 8,
         "updated_at": "2026-12-11",
         "storyboard_file_id": "1M4v5_1xbPx8OjdHsUfNehHubcG4l7KUn"
       }
     ]
   }
   ```
   Update `registry.json` **in-place** (jangan hapus & buat file baru agar File ID `1f-Kvl3GJm1u9ZitZ72HTcu3m-Sdo6oMY` tetap sama):
   ```bash
   gdrive mutate update 1f-Kvl3GJm1u9ZitZ72HTcu3m-Sdo6oMY /path/ke/registry.json --mime-type application/json
   ```

> **Catatan teknis webhook n8n:** Pada n8n, route dinamis `:slug` otomatis diprefix `webhookId`. Node `Webhook Guide` di workflow `z3GfOCa0pYiNMuvX` memakai `webhookId: "guides"` dan `path: ":slug"`, sehingga path publiknya persis `/webhook/guides/{slug}`. Jangan ubah `webhookId` atau `path` node tersebut.
> **Alternatif S3/CDN:** Jika suatu saat aset dipindahkan ke AWS S3 atau CDN, cukup ganti nilai `image` di `storyboard.json` ke URL `https://...` baru—tidak perlu ubah workflow atau view.

---

## Schema `storyboard.json`

```json
{
  "title": "Cara Menggunakan Bulk Update Sales Order",
  "module": "Business Development",
  "summary": "Ringkasan singkat fitur untuk kartu katalog /guides.",
  "updated_at": "2026-12-10",
  "viewport": {
    "width": 1920,
    "height": 992
  },
  "steps": [
    {
      "step": 1,
      "image": "https://lh3.googleusercontent.com/d/FILE_ID_1",
      "actionType": "Inspect & Fill",
      "title": "1. Judul langkah singkat",
      "description": "Penjelasan bahasa end-user awam (tanpa nama tabel/kolom DB).",
      "tip": "Tips atau warning opsional.",
      "durationMs": 5500,
      "targetPct": { "x": 14.8, "y": 24.8, "w": 69.8, "h": 9.8 },
      "cursorPct": { "x": 28.0, "y": 28.5 },
      "zoom": { "scale": 1.18, "focusX": 40, "focusY": 20 },
      "calloutPos": "bottom-right"
    }
  ]
}
```

| Field Step | Keterangan |
|---|---|
| `image` | URL `https://...` (direkomendasikan: `https://lh3.googleusercontent.com/d/{FILE_ID}`) atau nama file lokal (`step-1.webp`) |
| `targetPct` | Kotak hotspot target dalam persentase (`0..100`) terhadap `viewport` (`x`, `y`, `w`, `h`) |
| `cursorPct` | Posisi ujung kursor animasi (`x`, `y` dalam `%`) |
| `zoom` | Opsional — `scale` (`1.0`–`1.6`) + titik fokus (`focusX`, `focusY` dalam `%`); satu screenshot bisa dipakai ulang untuk beberapa step dengan fokus zoom berbeda |
| `calloutPos` | Posisi kartu teks di layar desktop: `top-left`, `top-right`, `bottom-left`, `bottom-right` *(di layar HP `< 768px` otomatis turun ke bawah gambar agar tidak menutupi screenshot)* |

---

## Panduan Membuat Guide Baru (Untuk Agent Berikutnya)

1. **Pahami fitur secara menyeluruh:** Baca dokumentasi menu terkait di `docs/qa-docs/{menu-slug}/` (`knowledge-base.md`, `requirement.md`, `user-guide.md`) agar istilah, batas filter/validasi (mis. max range hari, kondisi tabel awal sebelum filter dipilih), dan arti tiap kolom akurat untuk end-user awam.
2. **Capture read-only UI dari awal s/d akhir:** Buka halaman fitur (misalnya di `staging.olshoperp.com`), jalankan flow **secara read-only** mulai dari kondisi awal/kosong -> filter -> isi form/aksi -> hasil/tabel/export (jangan mutasi data), lalu ambil screenshot WebP (~`1920x992`) beserta koordinat elemen target (`getBoundingClientRect()` dikonversi ke `%` terhadap `window.innerWidth`/`window.innerHeight`).
   - Mask/sensor data sensitif (kode/nama/nominal produksi) sebelum screenshot jika diperlukan.
3. **Upload aset ke Google Drive:**
   - Buat subfolder `{slug}` di folder Drive `1Hiz69eiKqJnw4BzgRmD09RzvlulzAdKl` dan pastikan dapat diakses `anyoneWithLink`.
   - Upload screenshot `{slug}-step-{N}.webp`, ambil tiap `FILE_ID` untuk field `image` (`https://lh3.googleusercontent.com/d/{FILE_ID}`).
   - Upload `{slug}-storyboard.json` ke subfolder `{slug}/`, lalu update `registry.json` (`1f-Kvl3GJm1u9ZitZ72HTcu3m-Sdo6oMY`) in-place menggunakan `gdrive mutate update`. *(Jika guide yang sudah ada direvisi, cukup `gdrive mutate update` pada `{slug}-storyboard.json` dan `registry.json`.)*
4. **Verifikasi Hub Live (Zero-Deploy):**
   - Pastikan `https://n8n.olshoperp.com/webhook/guides` menampilkan kartu guide baru (`HTTP 200`).
   - Buka `https://n8n.olshoperp.com/webhook/guides/{slug}` via `curl` (`HTTP 200`) dan via browser Chrome: pastikan semua step tampil tanpa broken image (`lh3.googleusercontent.com` `HTTP 200`), zero console error, dan posisi spotlight/callout rapi di desktop & mobile.
5. **Mirror ke Git Repo `olshoperp`:**
   - Simpan salinan `storyboard.json` di `docs/qa-docs/_meta/interactive-guides/{slug}/storyboard.json` (jangan commit file `.webp` ke repo Git).
   - Commit & push ke `dev` setelah disetujui agar route mirror `/guides` tetap sinkron dengan Hub n8n.
6. **Integrasi masa depan ke `/docs` (FE):** Saat `olshoperp-frontend` siap menampilkan interactive guide inline di `/docs`, `InteractiveGuideService::getGuide($slug)` sudah menghasilkan payload JSON terstruktur yang siap di-consume oleh komponen Vue tanpa mengubah format `storyboard.json`.
