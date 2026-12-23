# Moira — referensi aset & snapshot

Sumber: `moira-breakdown-tugas-dan-goals.md` (diperbarui 23-12-2026 WIB). Path di bawah = path di server Moira, bukan di repo ini.

## Aset

| Komponen | Lokasi / link | Fungsi |
|----------|---------------|--------|
| Folder kerja | `/home/box/shared/test-data-bank/` | Repositori bersama Test Data Bank |
| Katalog (SoT) | `/home/box/shared/test-data-bank/catalog.md` | Semua data uji + status + kondisi |
| Katalog HTML | `/home/box/shared/test-data-bank/catalog.html` | Versi baca manusia |
| Katalog online | https://telegra.ph/Katalog-Test-Data-OlshopERP-Staging-11-02 | Disinkron tiap run |
| Antrean menu | `…/menu-queue.md` | 93 menu + progres + commit hash `requirement.md` |
| Resep | `…/recipes/` | 43 resep (SQL screening + langkah UI + verifikasi) |
| Peta ketergantungan | `…/dependency-map.md` | Urutan relasi antar menu |
| Kesiapan master | `…/master-readiness.md` | Master data per company 153 / 112 / 13 |
| Sumber requirement | `/workspace/olshoperp-docs/qa-docs/<menu>/requirement.md` | Dasar kondisi validasi |
| Login Moira | `…/tools/moira-login.mjs` | Login Playwright terisolasi |
| Alokasi ID | `…/tools/next-td-id.mjs` | Generator atomik `TD-xxxx` |
| Build HTML | `…/tools/build-catalog-html.mjs` | `catalog.md` → `catalog.html` |
| Query DB | `/workspace/agent-db-tools/agent-db-query.mjs` | SQL read-only ke `staging_olshoperp` |

Telegram: grup QA, thread `51623`.

## Snapshot progres (23-12-2026) — cepat usang, cek `menu-queue.md` / `catalog.md`

Antrean 93 menu:

| Status | Jumlah | Menu |
|--------|--------|------|
| `stocked` | 3 | `businessdevelopment-category-price` (TD-0063..0068, `TDB:CP:*`), `businessdevelopment-variable-price` (TD-0055..0062, `TDB:VP:*`), `supplychain-adjustment-addition` (TD-0069..0078, `TDB:AI:*`) |
| `mapped` | 2 | `sales-order-general` (TD-0044..0051, `TDB:SOG:*`; sisa `VOID`, `CLOSED`, `BUNDLE`), `businessdevelopment-pricelist-product` (TD-0052..0054, `TDB:PLP:*`; state-changing menunggu baris pricelist untuk category QA) |
| `blocked` | 1 | `businessdevelopment-sales-order-general` (tanpa `requirement.md`; dicakup `sales-order-general`) |
| `pending` | 87 | sisa Supply Chain dan Finance Accounting |

Katalog: 35 available, 18 reserved, 7 consumed, 8 blocked, 0 stale. Resep terdokumentasi: 43.
