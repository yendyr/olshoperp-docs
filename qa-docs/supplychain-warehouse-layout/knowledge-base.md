---
doc_type: knowledge-base
menu: supplychain-warehouse-layout
menu_name: "Warehouse Layout"
version: 1.2
last_updated: 2026-12-28
owner: QA - Yemima
status: review
audience: operator
sections:
  core: [what-is, glossary, can-cannot, faq, help]
  modular: [data-source, status-badge, how-to, troubleshooting]
---

# Warehouse Layout — Knowledge Base

> **Status v1.1 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira. Layout hanya dibuat lewat import file .xlsx (Name wajib maks 50, Description maks 150, file wajib .xlsx dengan batas ukuran upload). Edit hanya Name/Description (file bisa diganti lewat Change File). Hapus = detail + file ikut dihapus. Form punya tab Basic Information, Tree Details, Warehouse Structure, Audit Log. Spasi di Excel dirapikan otomatis (ETM-9264).
>
> Card acuan: [ETM-3370](https://erpintegration.atlassian.net/browse/ETM-3370), [ETM-3371](https://erpintegration.atlassian.net/browse/ETM-3371), [ETM-3372](https://erpintegration.atlassian.net/browse/ETM-3372), [ETM-3373](https://erpintegration.atlassian.net/browse/ETM-3373), [ETM-5263](https://erpintegration.atlassian.net/browse/ETM-5263), [ETM-5265](https://erpintegration.atlassian.net/browse/ETM-5265), [ETM-5323](https://erpintegration.atlassian.net/browse/ETM-5323), [ETM-9264](https://erpintegration.atlassian.net/browse/ETM-9264), [ETM-10818](https://erpintegration.atlassian.net/browse/ETM-10818). Bulk delete (ETM-4662) masih PENDING DISCUSSION.

## 1. Apa itu Warehouse Layout?

**Warehouse Layout** menyimpan snapshot/layout struktur gudang yang di-**import** dari file Excel. Setiap layout punya nama, deskripsi, file arsip, dan detail baris yang mereferensi node **Warehouse Structure** yang sudah ada.

## 2. Glosarium

| Istilah | Arti |
|---------|------|
| **Layout** | Header record import (`scm_warehouse_layouts`) |
| **Layout Detail** | Baris warehouse dalam layout (`scm_warehouse_layout_details`) |
| **Template** | File `warehouse-layout-default.xlsx` di FE public |

## 3. Yang Bisa / Tidak Bisa Dilakukan

### Bisa
- Import layout baru via upload Excel (create + validasi + import)
- Lihat datalist name/description
- Edit name/description layout existing
- Lihat detail tree/grid per layout
- Hapus layout (detail + file dihapus via job)
- Download template Excel dari datalist

### Tidak Bisa
- Create layout manual tanpa file Excel (tidak ada `store` CRUD biasa — hanya `import`)
- Import file non-xlsx atau melebihi ukuran config upload

## 4. Cara Pakai (How-To)

1. **SCM → Master → Warehouse Layout**.
2. Download **template** jika perlu.
3. **Create** / Import → isi Name, Description, upload file `.xlsx`.
4. Setelah sukses, buka detail untuk melihat tree warehouse dalam layout.
5. Edit metadata atau hapus layout jika tidak dipakai.

## Aturan FIFO baru (TO-BE)

**Belum dirilis.** Saran lokasi pengambilan mengikuti stok yang paling lama dibeli. Sistem tetap mengutamakan satu rak yang cukup, lalu mengambil stok dengan **Purchase Inbound Date** paling lama. Kalau tanggal itu kosong, dipakai tanggal masuk gudang. Penjelasan: [FIFO Purchase Inbound Date](#sf-lingo:SF-FIFO-01).

## 5. Troubleshooting

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| Import gagal validasi | Format Excel salah | Ikuti template |
| File too large | > config upload size | Perkecil file |
| Layout kosong | Warehouse code di Excel tidak match | Pastikan struktur sudah ada |

## 6. FAQ

**Q: Apakah import mengubah Warehouse Structure?**
A: Import memetakan ke warehouse existing (`WhLayoutImport`) — bukan membuat struktur baru (verifikasi di QA).
