---
doc_type: knowledge-base
menu: supplychain-mutation-transfer-void
menu_name: "Void Transfer"
version: 1.3
last_updated: 2026-12-28
owner: QA - Yemima
status: review
audience: operator
---

# Void Transfer — Knowledge Base

> **v1.2 (23 Des 2026):** ditulis ulang dari kode `dev` + card Jira. Banner DRAFT otomatis dicabut. Isi v1.0 yang generik (template semua mutasi stok) diganti perilaku spesifik menu ini.

## 1. Apa itu Void Transfer?

Menu **Void** (sidebar SCM → Transfer → Void; form berjudul *Transfer Void*) berisi dokumen **pengembalian stok order yang di-void** dari gudang virtual **Voided Order** ke lokasi gudang fisik. Kode dokumen berawalan **TFV-** (ETM-8358).

Dokumen **tidak dibuat manual** — datalist tidak punya tombol Create. TFV dibuat sistem saat Sales Order di-void ketika stoknya **sudah keluar rak** (sudah di-pick, check, pack, atau ship). Tugas user: **memilih Location Destination** lalu **approve**.

| Item | Nilai |
|------|-------|
| Route UI | `/supplychain/mutation-transfer-void` |
| API prefix | `supplychain/mutation-transfer-void` |
| Kode dokumen | `TFV-…` |
| Gudang asal | Gudang virtual Voided Order di Building order diproses |
| Gudang tujuan | Kosong saat dibuat — dipilih user (lokasi fisik) |

**Bukan untuk void saat order masih di Wave.** Di tahap Wave stok masih berupa reserved di TF Wave, belum pindah ke Voided Order. Pelepasannya lewat pembersihan TF Wave (ETM-17109 / ETM-17110), bukan lewat menu ini — lihat [SP §5.8.1](../omni-sales-platform/requirement.md#581-reserved-transfer-wave-saat-void-to-be--etm-17109).

## 2. Glosarium

| Istilah | Arti |
|---------|------|
| Voided Order | Gudang virtual penampung stok order yang di-void setelah keluar rak |
| Building Origin | Asal stok (Voided Order di Building terkait) |
| Location Destination | Lokasi fisik tujuan pengembalian stok |
| Trx. Ref | Sales Order asal |

## 3. Kapan TFV muncul?

```mermaid
flowchart LR
    SO["Sales Order di-void"] --> Q{"Stok sudah keluar rak?"}
    Q -->|"Masih di Wave"| W["Lepas reserved TF Wave - bukan TFV"]
    Q -->|"Sudah pick / check / pack / ship"| V["Stok dipindah otomatis ke Voided Order"]
    V --> TFV["TFV dibuat - Location Destination kosong"]
    TFV -->|"User pilih lokasi + Approve"| WH["Lokasi gudang fisik"]
```

Jalur yang men-*generate* TFV: void dari Sales Order, serta penyelesaian Picking List, Checking List, Packing List, dan Shipping List untuk order yang sudah void. Transfer dari gudang Picked ke Voided Order di-approve otomatis (ETM-8688); TFV-nya tetap Open.

## 4. Yang Bisa / Tidak Bisa Dilakukan

### Bisa
- Melihat daftar TFV (kolom TRX. CODE / TRX. DATE, Building Origin, Location Destination, PRODUCT, Trx. Ref, Trx. Status)
- Advanced filter, Show Deleted Data
- Mengisi **Location Destination** lalu Save
- Approve / reject satu dokumen atau **bulk approve**
- Print, audit log, approval log

### Tidak Bisa
- Membuat TFV dari menu ini (tidak ada tombol Create)
- Mengubah field selain Location Destination (ETM-10731)
- Menghapus baris detail atau import detail (ETM-10731, ETM-14760)
- Approve tanpa Location Destination ("The warehouse destination field is required.")
- Menghapus TFV yang sudah approved
- Unapprove (hanya aktif di environment development/local)

## 5. Cara Pakai (How-To)

1. Buka **SCM → Transfer → Void**, filter Trx. Status = Open.
2. Buka dokumen, cek Trx. Ref (Sales Order) dan produk.
3. Pilih **Location Destination** (lokasi fisik tempat barang dikembalikan), klik **Save**.
4. Klik **Approve**.
5. Stok pindah dari Voided Order ke lokasi tujuan dan kembali tersedia.

## Aturan FIFO baru (TO-BE)

**Belum dirilis.** Barang yang dikembalikan lewat Void Transfer tetap membawa tanggal pembelian awalnya. Sistem tetap mengutamakan satu rak yang cukup, lalu mengambil stok dengan **Purchase Inbound Date** paling lama. Kalau tanggal itu kosong, dipakai tanggal masuk gudang. Penjelasan: [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

## 6. Troubleshooting

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| "The warehouse destination field is required." | Location Destination belum diisi | Pilih lokasi, Save, lalu approve |
| "This stock mutation transfer doesn't have any detail data" | TFV tanpa baris | Cek Sales Order asal |
| "The system is calculating the ending stock…" | Kalkulasi ending stock berjalan | Tunggu, lalu approve lagi |
| "Approval is being processed…" | Approve ganda | Refresh halaman |
| Order void tapi tidak ada TFV | Order di-void saat masih di Wave | Normal — reserved dilepas dari TF Wave |
| Lokasi tujuan tidak muncul di pilihan | Pilihan hanya lokasi fisik aktif dalam pohon gudang yang sama | Cek Warehouse Structure |

## 7. FAQ

**Q: Kenapa Location Destination kosong?**
A: Sistem sengaja tidak menebak tempat barang dikembalikan; user yang menentukan lokasi raknya.

**Q: Apa beda dengan Transfer Internal biasa?**
A: TFV khusus stok order void dari gudang Voided Order dan dibuat otomatis; Transfer Internal dibuat manual.

## 8. Relasi Menu

| Menu | Hubungan |
|------|----------|
| Sales Order (Platform / General) | Void order memicu TFV |
| Picking / Checking / Packing / Shipping List | Penyelesaian dokumen untuk order void memicu TFV |
| [Cancelled Order](../supplychain-cancelled-order/) | Daftar order void/rejected |
| [Broken](../supplychain-mutation-transfer-scrap/) | Menu saudara untuk barang rusak |

## Related Documents

| Doc | Path |
|-----|------|
| Requirement | [requirement.md](./requirement.md) |
| Technical | [technical.md](./technical.md) |
| User Guide | [user-guide.md](./user-guide.md) |
