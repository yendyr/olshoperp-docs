# Bulk Update Sales Order — Dokumentasi QA

Menu **Bulk Update Sales Order** — dokumen massal untuk mengubah detail Sales Order (ganti System SKU, qty, unit price, tambah SKU) tanpa edit order satu per satu.  
Route: `/businessdevelopment/bulk-update-sales-order`  
Sidebar: **Business Development** → di bawah **All Sales Order**

| Dokumen | File | Audience | Status |
|---------|------|----------|--------|
| Knowledge Base | [knowledge-base.md](./knowledge-base.md) | Operator | draft |
| Requirement | [requirement.md](./requirement.md) | PM, QA | review |
| Technical | [technical.md](./technical.md) | Developer | draft |
| User Guide | [user-guide.md](./user-guide.md) | Publish eksternal | pending |

**Version (3 layer):** 1.2 · **Last updated:** 2026-12-23 18:22  
**Jira:** [ETM-17847](https://erpintegration.atlassian.net/browse/ETM-17847) (menu) · [ETM-17854](https://erpintegration.atlassian.net/browse/ETM-17854) (audit log) · [ETM-17855](https://erpintegration.atlassian.net/browse/ETM-17855) (Import Detail Lines) · [ETM-18840](https://erpintegration.atlassian.net/browse/ETM-18840) (Approve All Orders)  
**Prototype (info only):** [Claude artifact](https://claude.ai/artifact/KeyhPfGdij3vRYa7Xzxcxx) — visual UI bukan acuan; ikut standar komponen OlshopERP.

## Related menus

| Menu | Alasan |
|------|--------|
| [All Sales Order](../all-sales-order/) | Hasil akhir perubahan order terlihat & diuji di sini |
| [Dev - Sales Order](../sales-order-general/) | Order tipe general (Draft / Rejected / Unapprove → Draft) |
| [Dev - Sales Platform](../omni-sales-platform/) | Order tipe platform; replace SKU tetap linked product platform |
| [Store](../omni-store-binding/) | Auto Add VAT (Platform Orders) |
| [System Product](../master-system-product/) | SKU pengganti / Add SKU; Sales VAT |

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.2 | 2026-12-23 18:22 | Status belum live jadi AS-IS setelah dicocokkan dengan kode Merdian (ETM-17847 / 17854 / 17855); GAP-BUSO-01 s.d. 04 ditutup, GAP-BUSO-06 ditambah (ETM-18839). Approve All Orders tetap TO-BE (ETM-18840) |
| 1.1 | 2026-12-23 18:06 | Approve order pindah dari Process Log ke tombol **Approve All Orders** di halaman utama setelah BUSO Approved; status Detail Lines langsung ter-update. Ketentuan lama (Approve Updated Orders dari Process Log) jadi AS-IS sampai card selesai (TO-BE, ETM-18840) |
| 1.0 | 2026-11-27 16:28 | Initial TO-BE: menu BUSO (Opsi 1), Stop Auto Approve satu arah, Process Bulk, Audit Log BS+SO, Import Detail Lines lengkap (ETM-17847 / 17854 / 17855). Tanpa Warehouse Process di Import SO General |

**Maintenance owner:** QA — Yemima
