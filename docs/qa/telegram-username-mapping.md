# Mapping Username Telegram ↔ Nama ↔ Jira Account ID

> **SoT:** `olshoperp/docs/qa/` (branch `dev`) — ubah di repo `olshoperp` dulu, lalu mirror ke `olshoperp-docs/docs/qa/`. Jangan edit mirror lebih dulu.


Referensi internal untuk agent saat perlu mengubah **nama orang** (mis. "dama", "yoga") menjadi **`@username` Telegram** yang benar, dan untuk tim Dev menjadi **Jira `accountId`**.

**Aturan pakai:**
- Pencocokan wajib **exact match** ke kolom `Username Telegram`. Jangan menebak dari nama parsial.
- Jika nama tidak ada di tabel, atau cocok dengan lebih dari satu baris, agent **wajib bertanya** ke prompter.
- Entri bertanda ⚠️ belum terverifikasi dan jangan dipakai untuk mention otomatis sebelum dicek ulang.
- Sumber: daftar admin grup (Telegram Bot API `getChatAdministrators`, 10/12/2026), daftar yang diberikan prompter (10/12/2026), dan mapping Dev dari workflow n8n.

---

## 1. Admin Grup Telegram (`-1002223489920`, 8 admin)

| Username Telegram | Nama Tampil (Telegram) | Catatan |
|---|---|---|
| `@yemimatifani` | Yemima Krisdian Tifani | Owner QA, pemilik requirement |
| `@yendyrach` | Rachmatulloh | Dikenal sebagai "Pak Yendy" / "Mas Yendy" |
| `@rifaariana` | rifa | |
| `@Damayanti1510` | Dama | Cocok untuk input "dama" |
| `@egadirga` | ed | Dev |
| `@Jeiniiii` | ❥ ⒿⒺⓃⓃⒾ (Jeini) | Dev |
| `@rizkyoctavia` | Kiky | Alias: "Kiki" / "Kiky" (dikonfirmasi prompter 18/12/2026; requestor RQ-00983) |
| `@LUKASTAN94` | Lukas | |

---

## 2. Member Grup Lain (dari daftar prompter, 10/12/2026)

| Username Telegram | Nama / Alias | Catatan |
|---|---|---|
| `@apriliakarina30` | April | Alias: "april", "mba april". Finance. Dikonfirmasi prompter 22/12/2026 |
| `@mina` | Mina | Alias: "mina", "bu mina". Username lama tertulis `Min@` (tidak valid), diganti `@mina`. Dikonfirmasi prompter 22/12/2026 |
| `@merdianyp` | — | Requestor di beberapa RQ (mis. RQ-00948, RQ-00949, RQ-00973) |
| `@arlinkharisma` | — | |
| `@dapirdaa` | Dapirda | Dev |
| `@Ilyasabdurrohim` | Ilyas | Submitter fixed untuk jalur agent submit |
| `@lidlidiaa` | — | |
| `@excalioz` | yoga | Alias: "yoga" |
| `@mankim_indonesia` | lukman hakim | Alias: "lukman hakim" |
| `@anggirizkillahp` | — | |
| `@SMBGROSIR` | lia | Alias: "lia" |
| `@Refiyoganando` | — | |
| `@shafiraayy` | — | |
| `@Al_farizie12` | salman | Alias: "salman" |
| `@putrianis19` | — | |
| `@Endrawandwp` | — | |
| `@kartikaaac` | — | |
| `@grsteviani` | Georgia Steviani, vivi | Alias: "vivi", "georgia" |

### Entri Tanpa Username Valid / Perlu Dicek ⚠️

| Nama yang disebut | Masalah | Tindakan |
|---|---|---|
| Naufal | Tidak ada username. `@naufal` saat diketik muncul sebagai teks biasa | Minta prompter konfirmasi username yang benar |
| fadia anugerah | Tidak ada username | Minta prompter konfirmasi |
| Wayanpuji | Tidak jelas apakah ini username atau nama | ⚠️ Cek ulang |
| Purchasing Garment | Nama departemen/grup, bukan orang | Jangan dipakai sebagai mention |
| Marisza Sasabila | Tidak ada username | Minta prompter konfirmasi |

---

## 3. Mapping Tim Dev → Jira `accountId` (dari workflow n8n)

Sumber: map `userMap` di node code workflow n8n (`Syntax Configuration Bug`, dan map serupa di workflow Jira Events Monitor & Testcase Gatekeeper). Hanya key yang berupa username Telegram yang ditampilkan di sini.

| Username Telegram | Jira `accountId` | Status |
|---|---|---|
| `@yemimatifani` | `70121:4ae91cca-e288-40ee-aed0-32b6050a1bc1` | Konsisten di 3 workflow |
| `@egadirga` | `6091127d4424570071081056` | Konsisten |
| `@dapirdaa` | `630c4b7f9796033b256b906d` | Konsisten |
| `@Jeiniiii` | `625e6030fd06270069bf6920` | Konsisten |
| `@Heri_Efendi` | `712020:a38f037e-7f59-425c-b543-2252fc385f3a` | Konsisten |
| `@faisallbhr` | `712020:17f2bde2-783f-4861-92fb-024c8cfb442a` | Konsisten |
| `@alvinn_ardi` | `63fdf7d44d5e4b44e231530b` | Konsisten |
| `@dlo_meeree` | `600e88f0332cbe0070b39f09` | Konsisten |
| `@davidjrggbro` | `5e6f1d9634aeb80c3a2fe687` | Konsisten (2 workflow) |
| `@mellyanat` | `712020:975198ce-42b0-4cc4-a0be-b65781c21f0b` | Konsisten |
| `@kevinaqila` | `712020:555719e2-6644-4607-8213-d71eaa26d114` | ⚠️ Ada 2 nilai berbeda (lihat konflik) |
| `@qudumawang` | `712020:0c17e089-3209-4e99-ae60-aa13d745cb57` | ⚠️ Ada 2 nilai berbeda (lihat konflik) |
| `@devintern` | `712020:a4e6703a-050a-4a64-aa35-9995bf67e080` | Konsisten |
| `@rendezvuous` | `712020:a4e6703a-050a-4a64-aa35-9995bf67e080` | Sama dengan `@devintern` (nilai identik, perlu dicek apakah akun sama) |
| `@amiraazulfa` | `712020:a4e6703a-050a-4a64-aa35-9995bf67e080` | Sama dengan `@devintern` (perlu dicek) |

### Konflik yang Perlu Dicek ⚠️
- `@kevinaqila`: workflow A dan B memakai `712020:555719e2-…`, tapi workflow C memakai `712020:a4e6703a-…` (nilai yang sama dengan `@devintern`).
- `@qudumawang`: dua workflow memakai `712020:0c17e089-…`, tapi workflow C memakai `712020:a4e6703a-…`.
- Nilai `712020:a4e6703a-…` dipakai bersama oleh `@devintern`, `@rendezvuous`, `@amiraazulfa`, dan (di satu workflow) `@kevinaqila` / `@qudumawang`. Kemungkinan ada copy-paste salah di salah satu workflow. Perlu verifikasi di Jira sebelum dipakai untuk assign otomatis.

---

## 4. Catatan Operasional
- Mention di pesan Telegram memakai `@username` persis seperti tabel (huruf besar/kecil berpengaruh di tampilan, tapi Telegram tidak case-sensitive saat mencari).
- Jika mapping ini berubah (ada member baru, username ganti), update tabel ini dan cek juga map `userMap` di workflow n8n.
