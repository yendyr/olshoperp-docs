---
doc_type: source-of-truth
menu: businessdevelopment-report-price
menu_name: "Report Price (Show Price · History Price · Modal Sales History)"
version: 1.0
last_updated: 2026-12-07
owner: QA - Yemima
status: draft
jira_keys: [ETM-18011, ETM-18012, ETM-18014]
fr_url: https://yemimatifani.github.io/olshoperp-report-price-questions/?v=progress2
mockup_url: https://gemini.google.com/share/28917a898194ec5dd1219914dec5a885?skid=541db08a-8f41-41a2-a972-61f1ee3c6e00
---

# Report Price — Source of Truth

> **TO-BE** — Paket 3 kartu terpisah. Bahan split ke menu `businessdevelopment-show-price`, `businessdevelopment-history-price`, dan update `businessdevelopment-pricelist-product` (modal).  
> **Bukan** fitur “History Qty Penjualan 30 hari” yang out-of-scope ETM-17831 — modal ini = **Sales Order History** (ETM-18011).

## 1. Ringkasan Eksekutif

End user minta report harga + modal performa jual di Pricelist. Pengerjaan dipisah agar tidak saling nahan:

| Kartu | Jira | Request ID | Menu / area |
|-------|------|------------|-------------|
| A Modal Sales Order History | ETM-18011 | `reczz28h2Gzh2OlL` | Pricelist Product |
| B Show Price | ETM-18012 | `reczz28h2HIndjeY` | Report Busdev — menu baru |
| C History Price | ETM-18014 | `reczz28h2HuvdVh3` | Report Busdev — menu baru |

```mermaid
flowchart LR
  PL[Pricelist Product] -->|klik SKU fase 1| MOD[Modal Sales History]
  SP[Show Price report] -->|read harga Active non-POS| PL
  HP[History Price] -->|manual + sync events| PL
  MOD -.->|menyusul 3=C| SP
  MOD -.->|menyusul 3=C| HP
```

## 2. Keputusan terkunci (EU + IT)

| ID | Keputusan |
|----|-----------|
| EU-1 | History events = **manual Pricelist + Sync platform** (1=B) |
| EU-2 | Price tier di Show Price = **sembunyikan** (2=B) |
| EU-3 | Modal = **Pricelist dulu**; Show/History menyusul (3=C) |
| IT-POS | **POS exclude** di Show Price & History Price |
| IT-Modal | Default periode **7 hari**, toko **All**; order Approved/Completed (exclude Draft/Cancelled/Void); sumber platform + general |
| IT-ATS | Stock Show Price = ATS System Product **tanpa** filter gudang; 0 → merah |
| IT-Hist-grain | Satu baris per perubahan **Default Price** dan tiap **Category Active non-POS** (SKU × kolom harga × event) |
| IT-Hist-filter | Filter tanggal ada; default **30 hari**; pagination |

Mockup user: lihat `mockup_url` di frontmatter. Tracker: `fr_url`.

## 3. Kartu A — Modal Sales Order History (Pricelist)

- Klik **System Product SKU** di datalist Pricelist → modal (mockup “See more”): info produk + Total Sales, Total qty, Price Per Unit, tren harian.
- Quick select 7/30/60/90 + date range; Close menutup.
- Fase 1 hanya Pricelist; pasang di Show/History belakangan.

## 4. Kartu B — Show Price

- Menu baru Report Price / Busdev report; **read-only** (tidak edit harga).
- Kolom: SKU, Stock (ATS), Status Restock, kategori dinamis Active **non-POS**; **tanpa** Default Price; Price tier hidden.
- Tab: Semua / Restock / Tidak Restock. Search/filter/export pola report OlshopERP.

## 5. Kartu C — History Price

- Menu baru Report Price; harga lama/baru/selisih (+ hijau / − merah); Diubah oleh; Date/Time **setelah** Diubah oleh.
- Events: manual + sync; Default Price + Category Active non-POS; POS exclude.
- Tab Semua / Naik / Turun; filter tanggal default 30 hari.

## 6. Relasi menu

| Menu | Relasi |
|------|--------|
| Pricelist Product | Sumber harga; host modal A; event manual History |
| Category Price | Kolom Active non-POS di Show/History |
| System Product | ATS + Restock |
| Sales Order Platform / General | Angka modal |
| Variable Price | Konteks tier (tier kolom Show Price tetap hidden dulu) |

## 7. Gap Registry

| ID | Deskripsi | Status |
|----|-----------|--------|
| GAP-RP-01 | Exact status enum order platform/general untuk “Completed/setara” | Open — map saat ETM-18011 |
| GAP-RP-02 | Cara deteksi Category POS untuk exclude | Open — map field/type existing |
| GAP-RP-03 | Persistensi event History (tabel log baru vs reuse audit) | Open — ETM-18014 |
| GAP-RP-04 | Route/menu seeder exact di app | Open — saat implement B/C |

## 8. Out of scope paket ini

- Kolom Price tier isi/detail.
- Modal sales di Show/History (fase menyusul).
- POS di report.
- Fitur History Qty 30 hari ETM-17831 (tetap OOS kartu itu; diganti konteks oleh ETM-18011 yang beda).

## 9. Catatan teknis (path TBD)

FE usulan: `BusinessDevelopment/Pricelist/**` (modal), `BusinessDevelopment/Report/ShowPrice/**`, `BusinessDevelopment/Report/HistoryPrice/**`.  
BE: extend Pricelist + controller report baru. Detail → technical per menu setelah code land.
