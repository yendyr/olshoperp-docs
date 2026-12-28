---
doc_type: knowledge-base
menu: supplychain-mutation-transfer-scrap
menu_name: "Broken (Transfer Scrap)"
version: 1.2
last_updated: 2026-12-28
owner: QA - Yemima
status: review
audience: operator
---

# Broken (Transfer Scrap) — Knowledge Base

> **v1.1 (23 Des 2026):** ditulis ulang dari kode `dev` + card Jira. Banner DRAFT otomatis dicabut. Isi v1.0 yang generik (template semua mutasi stok) diganti perilaku spesifik menu ini.

## 1. Apa itu Broken (Transfer Scrap)?

Menu **Broken** (sidebar SCM → Transfer → Broken; breadcrumb *SCM › Transfer › Transfer Broken*) berisi dokumen **transfer internal barang rusak ke gudang Scrap**. Kode dokumen berawalan **TFS-**.

Dokumen **tidak dibuat manual dari menu ini** — datalist tidak punya tombol Create. Semua TFS di-*generate* sistem dari proses lain saat ada qty **Broken**. Tugas user di menu ini: memeriksa dan **meng-approve** TFS yang masih Open.

| Item | Nilai |
|------|-------|
| Route UI | `/supplychain/mutation-transfer-scrap` |
| API prefix | `supplychain/mutation-transfer-scrap` |
| Kode dokumen | `TFS-…` |
| Tipe | Transfer Internal (`process_type_id = SCRAP`) |
| Gudang tujuan | Gudang virtual **Scrap** milik Building gudang asal (diatur di Warehouse Setting → Building Configuration Broken & Void) |

## 2. Glosarium

| Istilah | Arti |
|---------|------|
| Broken | Qty barang rusak yang dicatat di proses asal (Failed Ship, terima transfer, retur, dll.) |
| Gudang Scrap | Lokasi virtual penampung barang rusak per Building |
| Building Origin | Gudang asal barang rusak (ditampilkan sampai level Building) |
| Location Destination | Lokasi tujuan = gudang Scrap |
| Trx. Ref | Dokumen asal yang men-*generate* TFS |

## 3. Dari mana TFS muncul?

| Sumber | Kapan TFS dibuat | Status setelah dibuat |
|--------|------------------|-----------------------|
| **Failed Ship** | Detail Failed Ship punya qty Broken | Ikut **di-approve otomatis** saat Failed Ship di-approve |
| **Sales Return** | Detail retur punya qty Broken | Ikut **di-approve otomatis** saat Sales Return di-approve |
| **Transfer External (terima barang)** | Qty diterima < qty kirim dan ada Broken | **Open** — user approve di menu ini (form hanya bisa approve, tidak bisa edit) |
| **Transfer Inbound** | Detail inbound punya qty Broken | **Open** — user approve di menu ini |
| **Checking List — ganti produk** | Produk diganti saat checking (alasan replace) | **Open**, lalu ikut **di-approve otomatis** saat Checking List di-approve |

Satu dokumen asal → satu TFS; baris broken berikutnya dari dokumen yang sama ditambahkan ke TFS yang sama.

## 4. Yang Bisa / Tidak Bisa Dilakukan

### Bisa
- Melihat daftar TFS (kolom TRX. CODE / TRX. DATE, Building Origin, Location Destination, PRODUCT, Trx. Ref, Trx. Status, CREATED AT / CREATED BY)
- Advanced filter, Show Deleted Data
- Approve / reject satu dokumen atau **bulk approve**
- Bulk delete dokumen yang boleh dihapus
- Print, audit log, approval log

### Tidak Bisa
- Membuat TFS baru dari menu ini (tidak ada tombol Create)
- Mengedit TFS yang asalnya gudang In Transit atau Pick, atau yang di-*generate* dari Transfer (Failed Ship / Transfer External) — hanya bisa approve
- Menghapus TFS hasil Transfer External ("You cannot delete this data because it auto generated from transfer external")
- Menghapus TFS yang sudah approved
- Unapprove (hanya aktif di environment development/local)

## 5. Cara Pakai (How-To)

1. Buka **SCM → Transfer → Broken**.
2. Filter Trx. Status = Open untuk melihat TFS yang menunggu.
3. Buka dokumen, cek Trx. Ref (dokumen asal), produk, dan qty.
4. Klik **Approve** (atau bulk approve dari datalist).
5. Setelah approved, stok pindah dari gudang asal ke gudang Scrap — cek di Real Time Stock / Stock History.

```mermaid
flowchart LR
    FS["Failed Ship"] --> TFS["TFS - Broken"]
    SR["Sales Return"] --> TFS
    TFE["Terima Transfer External"] --> TFS
    TI["Transfer Inbound"] --> TFS
    CL["Checking - ganti produk"] --> TFS
    TFS -->|Approve| SC["Gudang Scrap"]
```

## Aturan FIFO baru (TO-BE)

**Belum dirilis.** Barang rusak yang dipindah tetap membawa tanggal pembelian awalnya. Sistem tetap mengutamakan satu rak yang cukup, lalu mengambil stok dengan **Purchase Inbound Date** paling lama. Kalau tanggal itu kosong, dipakai tanggal masuk gudang. Penjelasan: [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

## 6. Troubleshooting

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| "A Scrap warehouse must be configured for the destination warehouse." (saat approve Transfer Inbound dengan Broken) | Building belum punya gudang Scrap | Atur di Warehouse Setting → Building Configuration Broken & Void |
| "This stock mutation transfer doesn't have any detail data" | TFS tanpa baris | Cek dokumen asal |
| "The system is calculating the ending stock…" | Kalkulasi ending stock sedang berjalan | Tunggu, lalu approve lagi |
| "Approval is being processed…" | Approve ganda / sedang diproses | Refresh halaman |
| Tombol Save tidak ada | TFS dari Transfer / In Transit / Pick — mode approve saja | Normal |
| "Quantity for origin or destination cannot exceed the transfer quantity." pada TFS dari Transfer External | Bug lama ETM-13924 (Done) | Bila muncul lagi, laporkan card Error baru |

## 7. FAQ

**Q: Kenapa tidak ada tombol Create?**
A: TFS hanya dibuat sistem dari proses yang mencatat qty Broken. Pemindahan barang rusak manual memakai Transfer Internal biasa.

**Q: Apakah approve TFS membuat jurnal?**
A: Tidak ada jurnal dari menu ini; TFS hanya memindahkan stok antar lokasi. (Jurnal barang rusak retur dibentuk oleh Sales Return — lihat ETM-14564.)

**Q: Ke mana barang rusak dipindahkan?**
A: Ke gudang Scrap yang diatur untuk Building gudang asal.

## 8. Relasi Menu

| Menu | Hubungan |
|------|----------|
| Failed Ship | Sumber TFS + auto-approve |
| Sales Return | Sumber TFS + auto-approve |
| Transfer External / Transfer Inbound | Sumber TFS (Open) |
| Checking List | Sumber TFS saat ganti produk + auto-approve saat checking di-approve |
| [Warehouse Setting](../supplychain-setting/) | Penentuan gudang Scrap per Building |
| [Void](../supplychain-mutation-transfer-void/) | Menu saudara untuk stok order void |

## Related Documents

| Doc | Path |
|-----|------|
| Requirement | [requirement.md](./requirement.md) |
| Technical | [technical.md](./technical.md) |
| User Guide | [user-guide.md](./user-guide.md) |
