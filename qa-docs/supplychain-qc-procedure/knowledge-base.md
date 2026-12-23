---
doc_type: knowledge-base
menu: supplychain-qc-procedure
menu_name: "QC Procedure"
version: 1.1
last_updated: 2026-12-23
owner: QA - Yemima
status: review
audience: operator
---

# QC Procedure — Knowledge Base

> **Status v1.1 (23 Des 2026):** dicocokkan ke kode `dev` + card Jira. Label UI datalist: CODE, Instruction Name, Total Activity, Applied Product (selalu 0). Detail di menu SCM hanya Activity Name + Sequence (label jawaban Yes/No/- tersimpan otomatis, tidak tampil di form). Code maks 15 saat create / 50 saat edit; Activity maks 30 saat create / 125 saat edit; Sequence angka 1–30 unik per template.
>
> Card acuan: [ETM-6091](https://erpintegration.atlassian.net/browse/ETM-6091) (revamp UIX), [ETM-6321](https://erpintegration.atlassian.net/browse/ETM-6321) (hapus detail tanpa modal konfirmasi), [ETM-6327](https://erpintegration.atlassian.net/browse/ETM-6327) (QC inactive tidak bisa dipakai di produk), [ETM-7284](https://erpintegration.atlassian.net/browse/ETM-7284) (Sequence wajib angka), [ETM-11906](https://erpintegration.atlassian.net/browse/ETM-11906) (cegah simpan ganda saat klik berulang).
>
> GAP-QC-01: kolom Applied Product selalu 0. GAP-QC-02: batas Code 15 vs 50 dan Activity 30 vs 125 beda antara create dan edit.

## 1. Apa itu QC Procedure?

**QC Procedure** (Receiving Inspection Template) adalah master **checklist quality control** berisi urutan aktivitas inspeksi dengan respons Yes / No / `-`. Template dipakai saat **receiving**, **checking**, dan **packing standardization** pada konfigurasi produk.

| Item | Nilai |
|------|-------|
| Menu | Supply Chain → Master → QC Procedure |
| Route UI | `/supplychain/qc-procedure` |
| API prefix | `supplychain/qc-procedure` |
| Tabel header | `scm_inspection_templates` |
| Tabel detail | `scm_inspection_template_details` |

## 2. Glosarium

| Istilah | Arti |
|---------|------|
| QC Procedure / Inspection Template | Header checklist (code, name) |
| Activity | Satu baris pertanyaan/cek dalam checklist |
| Sequence | Urutan aktivitas (1–30, unique per template) |
| `true_text` / `false_text` / `null_text` | Label respons — AS-IS hardcoded `Yes` / `No` / `-` |
| Applied Product | Kolom datalist jumlah produk pakai template (**stub: selalu 0**) |
| Packing Standardization | Panel produk assign QC untuk packing |
| Checking Standardization | Panel produk assign QC untuk checking |

## 3. Yang Bisa / Tidak Bisa Dilakukan

### Bisa

- CRUD header QC procedure
- Tambah/edit/hapus detail activity dengan sequence
- Assign template ke produk via Product Processing Configuration
- Lihat jumlah activity per template di datalist
- Audit log header + detail

### Tidak Bisa

- Mengubah label respons Yes/No/- per activity (hardcoded saat create)
- Duplikasi sequence dalam satu template
- Sequence di luar range 1–30
- Melihat applied product count yang akurat di datalist (stub)

## 4. Cara Pakai (How-To)

### Buat template baru

1. Buka **QC Procedure** → **Create**.
2. Isi Code (max 15 char on create), Name, Description.
3. Simpan header → buka form edit.
4. Di panel **Detail**, tambah activity:
   - **Activity** (teks pertanyaan, max 30 char on create)
   - **Sequence** (1–30, unik per template)
5. Ulangi untuk semua langkah QC.

### Assign ke produk

1. Buka **Product General** atau **Product Inventory Configuration**.
2. Panel **Packing Standardization** atau **Checking Standardization**.
3. Pilih QC Procedure → simpan (`setQcProcedure` / `checkingSetQcProcedure`).

### Nonaktifkan template

1. Edit header → status Inactive.
2. Template tidak muncul di select2 produk.

## 5. Troubleshooting

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| Sequence already taken | Duplikat sequence | Gunakan nomor urut lain |
| Activity terlalu panjang | Max 30 (store) vs 125 (update) | Pendekkan teks |
| Applied Product selalu 0 | Kolom stub di controller | Abaikan atau cek assign manual di produk |
| Detail grid error | Resource index vs primevue route mismatch | Gunakan endpoint `/qc-procedure-detail/primevue` |

## 6. FAQ

**Q: Apakah QC Procedure sama dengan menu Quality Assurance?**  
A: Ada duplikasi pages di `QualityAssurance/master/ReceivingInspectionTemplate/` — SCM menu canonical untuk supply chain.

**Q: Bisakah custom label Yes/No?**  
A: AS-IS tidak — disimpan constant meskipun form mengirim field custom.

## 7. Relasi Menu

| Menu | Hubungan |
|------|----------|
| Product General Configuration | packing/checking standardization |
| Product Inventory Configuration | packing/checking standardization |
| Receiving / Inbound | Downstream inspection execution |
| Virtual Warehouse Template | Applicability table (terpisah) |

## Related Documents

| Doc | Path |
|-----|------|
| Requirement | [requirement.md](./requirement.md) |
| Technical | [technical.md](./technical.md) |
