# Referensi — olshoperp-jira-card

Dipakai bersama [SKILL.md](SKILL.md). Struktur penuh historis: rule `12`.

## A. Konstanta ETM

| Item | Nilai |
|------|--------|
| Site / cloudId | `erpintegration.atlassian.net` / `44cc9820-3372-4c12-884c-698b1397173c` |
| Error | `10033` |
| Improvement | `10088` |
| Change Requirement | `10048` |
| Test Case | `10051` → skill authoring |
| Menu | `customfield_10429` |
| Request ID | `customfield_10495` — HARD rule `12`: key RQ (`RQ-36`) untuk card baru, `rec…` lama hanya pada card sebelum cutover, atau `none`; **dilarang** `REQ-…` / notulen label / `-`. Setelah create, verifikasi GET di rule `12` |
| Story Points | `customfield_10043` |
| Link | Relates |
| Jeda create | Minimum 3 detik antar create (beruntun dalam satu run ikut). Batch lain tetap 2-3 detik (rule `12`) |

Browse: `https://erpintegration.atlassian.net/browse/ETM-xxxxx`

## B. Template ringkas

### Error (finding)

```
## Judul: [Nama Menu] - short desc

**Summary** — apa rusak, di mana, pemicu
**Environment** — Menu/Fitur; Staging/…; URL (retest) edit bila ada
**Precondition Data** — data/state; code + URL; atau "Precondition tidak disebutkan"
**Steps to Reproduce** — label UI persis; buka URL edit dulu bila ada
**Expected Result** — dari requirement.md §…
**Actual Result** — (bagian description, BUKAN custom field) apa yang terjadi
**Additional Context** — atau "(tidak ada catatan tambahan)"
```

### Improvement

```
**Summary** / **Environment** / **Background**
**Request Asli (dari User)** — verbatim jika dari end user
**Example Data** / **Current Behavior (AS-IS)** / **Expected Improvement (TO-BE)**
**Acceptance Criteria** — terukur, dari docs
**Additional Context**
```

Footer auto (jalur Simple Request ID):  
`*Draf awal disusun otomatis berdasarkan requirement.md — tolong dicek ulang sebelum di-assign ke dev.*`

### Change Requirement

```
**Summary** / **Environment** / **Background**
**Current Behavior (AS-IS)** / **Requested Change (TO-BE)**
**Acceptance Criteria** / **Additional Context**
```

(Sesuaikan heading persis template rule `12` Tipe 3 bila regenerasi formal.)

## C. Hasil uji di card non-TC

Tulis di **komentar** Jira (template mirip skill card-testing reference §G). Jangan isi `customfield_10203`.

## D. Improvement Request ID — pointer

Simple vs konfirmasi: SKILL.md §3. Notify topic & gaya: rule `25` + `24`. Syarat masuk: Request ID = key RQ atau `rec…` lama (HARD rule `12`). `none`, `REQ-…`, `-`, kosong, atau spasi = tidak terisi / tidak valid — rule `25` tidak jalan. Bot idempotent: skip jika sudah ada "Request Asli (dari User)" / footer draf.
