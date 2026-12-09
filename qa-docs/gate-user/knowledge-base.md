---
doc_type: knowledge-base
menu: gate-user
menu_name: "User (Gate)"
version: 2.3
last_updated: 2026-12-09
owner: QA - Yemima
status: review
audience: operator
sections:
  core: [what-is, glossary, workflow, ui-buttons, role-assignment, warehouse-area, troubleshooting, faq]
---

# Master User — Knowledge Base

## Apa itu Master User?

**Master User** (menu **User**) mengelola akun yang bisa login ke OlshopERP — username, email, password, **assignment akses** ke company + role, dan **(TO-BE)** batasan warehouse per user.

| Item | Nilai |
|------|-------|
| Menu | Developer Setting → Setting → **User** |
| Route UI | `/gate/user` |
| API | `gate/user` |

Satu user bisa akses **beberapa company** dengan **role berbeda** per company. Saat login, sistem masuk ke **Default Company**.

---

## Glosarium

| Istilah | Arti |
|---------|------|
| Role Assignment | Baris Company + Role per user (`gate_role_pivots`) |
| Default Company | Assignment yang dipakai otomatis saat login (`is_default_company`) |
| Active | User aktif — harus ON untuk login |
| Is Verified | Email verified — harus ON untuk login (independen dari Active) |
| Show for All Company | Public — visible ke company lain |
| Allow Multi-Device Login | Izinkan login simultan di banyak device |
| Assigned Employee | Link ke data HR Employee (jika ada) |
| Warehouse Area Configuration (TO-BE) | Section batas WH per user — Whitelist atau Blacklist ([ETM-17926](https://erpintegration.atlassian.net/browse/ETM-17926)) |
| Whitelist | Hanya WH di list (+ child di bawah parent) yang boleh |
| Blacklist | Semua WH boleh kecuali yang di list (+ child di bawah parent) |

---

## Alur Kerja Operator

### Langkah 1 — Buat User

1. **Setting → User → Create**
2. Isi First Name, Last Name, Email, Username, Password + Re-type Password
3. Atur toggle: **Active** (default ON), **Is Verified** (default ON), **Show for All Company** (default OFF), **Allow Multi-Device** (default OFF)
4. Upload foto opsional
5. **Save & Next** → lanjut ke Role Assignment (edit mode)

### Langkah 2 — Role Assignment

1. Pilih **Company** (internal company active)
2. Pilih **Role**
3. Opsional: **Is Default Company**
4. Klik **Save** → baris muncul di datatable
5. Ulangi untuk company lain jika perlu

**Tips (notice kuning di form):**

- Jika tidak ada default company, **baris pertama/terbaru** otomatis jadi default
- Jika role user diubah, user **otomatis logout**

### Langkah 3 — Warehouse Area Configuration (TO-BE · ETM-17926)

1. Pastikan user sudah punya **≥1 Role Assignment** — kalau belum, section terkunci.
2. Scroll ke section paling bawah: **Warehouse Area Configuration**.
3. Pilih mode **Whitelist** atau **Blacklist**.
4. **Add Warehouse** — pilih WH dari company yang ada di Role Assignment (boleh parent sampai Region; child ikut).
5. Hapus satuan/bulk bila perlu. Ganti mode saat list terisi → konfirmasi Keep / Clear list.

| Mode | Efek singkat |
|------|----------------|
| Whitelist + list kosong (user baru) | Belum bisa pakai WH (di scope yang di-enforce) |
| Blacklist + list kosong (user lama migrasi) | Semua WH boleh (= AS-IS lama) |
| Whitelist + ada WH/parent | Hanya list itu + descendant |
| Blacklist + ada WH/parent | Semua kecuali list + descendant |

**Siapa boleh set:** privilege menu **User** — termasuk edit diri sendiri (beda Role Assignment yang memblok self-edit).

**Yang di-enforce fase ini:** pilih WH di transaksi (asal & tujuan), import yang isi WH, setting/master WH, aksi user yang auto-isi WH (mis. Skip Wave).  
Filter warehouse di 4 laporan SCM (Stock History, Real Time Stock, Product Mutation Stock, Transaction History) juga hanya menampilkan WH yang boleh diakses user (user Whitelist kosong tidak melihat WH di filter laporan itu).  
**Belum fase ini:** report lain (mis. Inventory Report, Inventory Detail, Stock Monitoring) dan advanced filter, API Token, job/pipeline tanpa aksi user.

### Langkah 4 — Edit / Nonaktifkan

| Kebutuhan | Cara |
|-----------|------|
| Blok login sementara | **Is Verified OFF** (assignment tetap) |
| Nonaktifkan user | **Active OFF** atau bulk deactivate di datalist |
| Ganti default company | Assign ulang dengan toggle Default ON — default lama otomatis OFF |
| Hapus akses ke 1 company | Delete row (kecuali row Default Company) |

---

## UI/UX — Tombol & Fitur

### Datalist

| Tombol/Fitur | Fungsi |
|--------------|--------|
| **Create** | Form user baru |
| **Edit** | Edit user + Role Assignment |
| **Delete user** | **Tidak tersedia** di datalist |
| **Bulk Activate/Deactivate** | Update status banyak user |
| **Column Show/Hide** | `filter_column=true` + Reset to Defaults |
| **Export Basic** | Export kolom visible + default |

### Form User Information

| Toggle | Default | Efek |
|--------|---------|------|
| Active | ON | OFF = tidak bisa login |
| Is Verified | ON | OFF = tidak bisa login |
| Assign to Employee | OFF | **Read-only** — di-set dari modul HR |
| Show for All Company | OFF | ON = public ke semua company |
| Allow Multi-Device Login | OFF | OFF = 1 device; login baru logout device lama |

### Role Assignment Datatable

| Row | Action |
|-----|--------|
| Default Company = No | **Delete** |
| Default Company = Yes | **Tidak bisa delete** |

### Warehouse Area Configuration (TO-BE)

| Kontrol | Fungsi |
|---------|--------|
| Mode Whitelist / Blacklist | Aturan akses WH |
| Add Warehouse | Tambah WH (parent → child ikut) |
| Hapus / bulk hapus | Cabut baris dari list |
| Change access method | Modal saat ganti mode + list terisi |

---

## Troubleshooting

| Gejala | Penyebab | Solusi |
|--------|----------|--------|
| Login gagal, Active ON | Is Verified OFF | Aktifkan Is Verified |
| Tidak bisa delete row company | Row = Default Company | Set default ke company lain dulu, atau Is Verified OFF |
| User logout sendiri | Role privilege diupdate / assignment changed / multi-device OFF | Re-login |
| "Cannot edit your own role data" | Assign role diri sendiri | Minta admin lain |
| Assigned Employee `-` | Belum link dari HR | Link di modul Employee |
| Login ulang wajib setelah assign | Token di-revoke by design | Normal — login lagi |
| Section Warehouse Area terkunci | Belum ada Role Assignment | Assign company + role dulu |
| `You don't have access to warehouse …` | WH di luar Whitelist/Blacklist | Admin: Add WH / ubah mode di User |
| Tidak bisa Skip Wave / aksi auto WH | WH autogenerate di luar akses | Sesuaikan Warehouse Area atau minta admin |

> **Pending items (PM §15):** Gap & action items yang harus di-close — [requirement §14](./requirement.md#14-pending-items-registry--harus-segera-di-close).

---

## FAQ

**Q: Apa beda Active vs Is Verified?**  
A: Keduanya harus ON untuk login. Is Verified berguna untuk cabut akses cepat tanpa hapus assignment.

**Q: Kenapa toggle Assign to Employee tidak bisa diklik?**  
A: By design — assignment employee dilakukan dari modul **HR Employee**, bukan dari form User.

**Q: Bisa 1 user punya role berbeda di company berbeda?**  
A: Ya.

**Q: User logout karena orang lain pakai akun yang sama?**  
A: Kemungkinan **Allow Multi-Device Login = OFF** — login baru menggantikan session lama.

**Q: Bisa atur Warehouse Area untuk akun sendiri?**  
A: Ya (TO-BE ETM-17926) — privilege **User** mengizinkan, termasuk self. Role Assignment tetap memblok self-edit.

**Q: Whitelist kosong berarti apa?**  
A: User baru: belum punya akses WH. User lama migrasi tanpa config: sistem perlakukan Blacklist kosong (= semua boleh).

---

## Related Documents

| Doc | Path |
|-----|------|
| Requirement | [requirement.md](./requirement.md) |
| Technical | [technical.md](./technical.md) |
| Master Role | [../gate-role/knowledge-base.md](../gate-role/knowledge-base.md) |
| Internal Company | [../generalsetting-internal-company/knowledge-base.md](../generalsetting-internal-company/knowledge-base.md) |
