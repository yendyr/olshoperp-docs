# Alur End-to-End: Request User, Summary Report & Routing Telegram (Agent Playbook)

> **SoT:** `olshoperp/docs/qa/` (branch `dev`) — ubah di repo `olshoperp` dulu, lalu mirror ke `olshoperp-docs/docs/qa/`. Jangan edit mirror lebih dulu.


Panduan end-to-end bagi agent untuk memproses **Request User** dari **Jira project RQ**: intake (manual atau auto-submit), menyilang-cek progres card kerja di **Jira ETM**, memperbarui **artifact HTML publik permanen** di `n8n.olshoperp.com`, serta mengirim notifikasi / diskusi / summary report ke **topic Telegram yang tepat**.

> **Sumber data sejak 21/12/2026:** antrian request ada di Jira **RQ**, bukan Lark. Jangan buka Lark, jangan cari tabel Lark, dan jangan anggap `recordId` sebagai nomor request.
>
> Rule webhook `28`, Request ID card, dan skill card sudah memakai Jira RQ. Jika katalog n8n di `qa-docs/` masih menulis Lark / ID `rec…`, teks katalog itu **sudah usang** untuk laporan request. Nomor yang disebut ke user adalah key RQ (`RQ-36`), bukan nomor lama `RQ-00980`. Card lama boleh masih berisi `rec…`.

> **Dokumen terkait:**
> - Playbook & Registry URL HTML permanen: [`docs/qa/n8n-public-html-artifacts.md`](./n8n-public-html-artifacts.md)
> - Mapping username Telegram ↔ nama ↔ Jira `accountId`: [`docs/qa/telegram-username-mapping.md`](./telegram-username-mapping.md)
> - Payload webhook request agent: rule `.cursor/rules/28-n8n-request-agent-webhooks.mdc` (repo `olshoperp-docs`) dan §1 playbook ini.
> - Card kerja tetap di project **ETM**. Request ID card baru = key RQ.

---

## 1. Sumber Data & Kunci Relasi

| Sistem | Endpoint / Site | Kunci Relasi | Catatan Penting |
|---|---|---|---|
| **Jira RQ (Request User) — baca & ubah** | `POST https://n8n.olshoperp.com/webhook/olshoperp-request-agent` | `requestNumber` / `jiraKey` = key RQ (`RQ-36`). `oldRequestNumber` = nomor lama (`RQ-00980`) bila ada | Action: `list`, `update`. Response `source` harus `jira-rq`. Nama workflow n8n masih memuat kata Lark; itu label lama |
| **Jira RQ — intake baru** | `POST https://n8n.olshoperp.com/webhook/olshoperp-agent-submit` | `requestNumber` dari response = key RQ | Membuat issue RQ status awal `Under Review` (lihat §2A). Bukan record Lark |
| **Jira ETM (card kerja)** | `https://erpintegration.atlassian.net` (`cloudId: 44cc9820-3372-4c12-884c-698b1397173c`) | Card baru: `customfield_10495` = key RQ (`RQ-36`). Card lama bisa masih berisi ID Lark `rec…` | Cari card lewat key RQ, **atau** `recordId` lama, **atau** link Relates ke issue RQ. Jangan hanya pakai `rec…` |
| **Jira RQ — baca langsung** | site ETM yang sama, project **RQ** | Issue key `RQ-…` | Site hanya `erpintegration.atlassian.net`. Jangan pakai site lain |
| **Artifact HTML Permanen** | `https://n8n.olshoperp.com/webhook/outstanding-requests` | Workflow n8n `dc6omwU5DFezi3AF` | User cukup refresh 1 URL yang sama |
| **Interactive User Guide (Supademo)** | **Utama (Zero-Deploy n8n Hub):** `https://n8n.olshoperp.com/webhook/guides/{slug}` *(katalog: `/webhook/guides`)* <br>**Mirror Laravel (post-deploy):** `https://api.tyas.olshoperp.com/guides/{slug}` / `https://api.merdian.olshoperp.com/guides/{slug}` | `{slug}` di Google Drive `registry.json` (`1f-Kvl3GJm1u9ZitZ72HTcu3m-Sdo6oMY`) + mirror `olshoperp/docs/qa-docs/_meta/interactive-guides/` | Panduan UI interaktif untuk end-user saat `Released`. Default share memakai n8n Hub `z3GfOCa0pYiNMuvX` (0 deploy server & 0 workflow baru). SOP: `olshoperp/docs/qa-docs/_meta/interactive-guides/README.md` + rule `28` |
| **Telegram** | Bot token di `olshoperp/.env` (`TELEGRAM_BOT_TOKEN`) | `chat_id` + `message_thread_id` | Ikuti tabel routing §4 |

---

## 2. Alur End-to-End Agent

```text
[0] (Opsional) Intake request baru dari requirement yang sudah FINAL
       │  ── gate: requirement final di docs + konfirmasi prompter (§2A)
       ▼
[1] Tarik daftar Request aktif dari Jira RQ (webhook action: "list")
    • Pastikan response source = "jira-rq"
    • Pakai requestNumber / jiraKey sebagai nomor request
       │
       ▼
[2] Cross-check card kerja Jira ETM
    • Cari cf[10495] = key RQ, atau cf[10495] = recordId lama, atau Relates ke issue RQ
    • Pisahkan Card Kerja (issuetype != "Test Case") vs Test Case
    • Abaikan card berstatus "Cancelled" dari pembilang & penyebut
       │
       ▼
[3] (Jika diminta) Sinkronkan status / Notes di issue RQ (action: "update")
       │
       ▼
[4] Perbarui Artifact Lokal & Publish ke URL Permanen n8n
    • Update data di `scratch/outstanding-requests-gen/generate.py` lalu generate
      `scratch/outstanding-requests-enduser.html` (`python3 -I generate.py <out> --real`)
    • Kunci estimasi durasi awal — JANGAN diperkecil saat progres maju
    • Update node `Respond HTML` di workflow `dc6omwU5DFezi3AF`
    • Verifikasi HTTP 200 di `https://n8n.olshoperp.com/webhook/outstanding-requests`
    • Update tabel Registry di `docs/qa/n8n-public-html-artifacts.md`
       │
       ▼
[5] Kirim Notifikasi / Diskusi / Summary Report ke Topic Telegram (§4)
    • Wajib cek konfirmasi prompter dulu, kecuali sudah eksplisit diminta kirim
```

### 2A. Auto-Submit Request (Requirement Final → Jira RQ)

**Gate sebelum submit (semua wajib):**
1. Requirement untuk menu tersebut sudah **final** di docs, dan agent **tidak** mengubah `requirement.md` sendiri (hanya Yemima, atau Hazel dengan `yemimadocs`).
2. Prompter sudah **mengonfirmasi** draf summary, menu, dan detail sebelum submit, kecuali sudah eksplisit diminta submit langsung.
3. **Anti-duplikat:** cek `action: "list"` berdasarkan summary/menu. Jika sudah ada, jangan submit ulang.

**Payload ke `olshoperp-agent-submit`:**

| Field | Wajib | Aturan |
|---|---|---|
| `type` | ya | `Request` atau `Bug` |
| `summary`, `menu`, `detail` | ya | Sama dengan validasi The Brain |
| `requestor` | ya | Username Telegram end user (lihat aturan penentuan di bawah). `@` ditambahkan otomatis |
| `department` | tidak | Isi jika diketahui |
| `chatId` | tidak | Default onboarding `-1002223489920` |
| `topicId` | disarankan | **Isi eksplisit** sesuai konteks (mis. `10810`), jangan dibiarkan kosong |

**Aturan penentuan `requestor` (urutan prioritas):**
1. Jika ada pesan permintaan asli di Telegram, ambil **pengirim pesan yang di-reply** (ini pengusul asli). Aturan ini sama dengan node `The Brain` di Feedback User Automation.
2. Jika tidak ada reply, ambil dari nama yang **disebut prompter**, lalu cocokkan **exact match** ke tabel [`telegram-username-mapping.md`](./telegram-username-mapping.md).
3. Jika tidak ketemu, atau cocok lebih dari satu baris, atau entri bertanda ⚠️ → **agent bertanya ke prompter**, tidak menebak.
4. Jangan pakai banyak nama sekaligus kecuali prompter menyebut eksplisit (field Requestor bisa memuat banyak nama, mis. `mas @egadirga , @Ilyasabdurrohim`).

**Catatan teknis:**
- `submitter` (`pic_submitter`) **selalu** `@Ilyasabdurrohim` karena di-hardcode di n8n. Ini bukan tanda bahwa Ilyas yang mengajukan.
- Status awal selalu `Under Review`.
- `type: Request` menjadi issue type **Request User**. `type: Bug` menjadi **[System] Problem**.
- Response submit yang sukses mengembalikan `requestNumber` = key RQ (contoh `RQ-36`). Pakai key itu. Jangan menunggu nomor Lark.
- Submit lewat webhook agent **tidak** mengirim tombol **Create Jira Card** di grup internal. Tombol itu muncul pada jalur Telegram `/submitrequest`.
- Jika response `400`, baca `missing` lalu minta prompter melengkapi, jangan submit ulang dengan data tebakan.

**Setelah issue RQ terbentuk (jika requirement final dan diminta):**
- Buat card Jira **Improvement** di ETM dengan `customfield_10495` = key RQ (`RQ-36`), lalu tautkan Relates ke issue RQ itu.
- Jangan isi Request ID card baru dengan ID Lark `rec…`.

### Aturan Perhitungan Progres & Estimasi
- **Progres IT** dihitung dari **card kerja non-TC** (`Improvement`, `Error`, `Change Requirement`, `Task`) dan **mengabaikan status `Cancelled`**.
- **Skenario uji (TC)** ditampilkan sebagai informasi pendukung (mis. `57/62 skenario Done`), bukan pengganti status card kerja.
- **Estimasi Durasi Awal (Locked):** estimasi yang sudah dikirim ke end user **tidak boleh diperkecil** saat progres berjalan cepat.
- **Tanggal Request Masuk (wajib di report):** tampilkan `Masuk: DD/MM/YYYY` di bawah key RQ. Untuk request hasil migrasi, `createdAt` dari list bisa tanggal pindah ke RQ, **bukan** tanggal user mengajukan. Jika deskripsi issue RQ memuat `Dibuat di Lark: ...`, pakai tanggal itu. Jika tidak ada tanggal asli, pakai `createdAt` dan sebutkan sumbernya. Jangan mengarang tanggal.
- **Tanggal Start Progress IT (wajib di report):** diambil dari **tanggal pertama kali card Jira kerja non-TC milik request tersebut masuk status `In Progress`** (bukan tanggal issue RQ dibuat, bukan tanggal `On Queue`). Jika request belum punya card yang pernah `In Progress`, tampilkan `Belum mulai`.
  - Cara ambil: changelog status Jira (`In Progress` pertama, paling awal) dari seluruh card kerja request itu yang `issuetype != "Test Case"` dan tidak `Cancelled`. Card dicari dengan key RQ, `recordId` lama, atau Relates ke issue RQ.
  - Tampilkan di report sebagai: `Start IT: DD/MM/YYYY (dihitung sejak mulai pengerjaan Dev)`.
- **Estimasi 2 Tahap (berlaku sejak 18/12/2026, menggantikan rumus `Est. Dev + Buffer QA & Fix`):** estimasi dan realisasi dihitung **per tahap** dalam **hari kerja** (Senin–Jumat di luar libur nasional/cuti bersama), agar waktu antre tidak membuat tim tampak delay.

  | Tahap | Jam mulai | Jam berhenti | Estimasi |
  |---|---|---|---|
  | **Dev** | card kerja non-TC pertama masuk `In Progress` | card kerja non-TC pertama masuk `QA Review` | Est. Dev |
  | **Uji & fix** | `TESTING PROGRESS` pertama (card kerja atau TC) | semua card kerja non-TC terminal (`Done`/`Closed`/`Cancelled`) | Est. Uji |

  - Card `Error` temuan, `RE-OPEN`, dan putaran perbaikan masuk ke tahap **Uji & fix** (bukan Dev), sesuai pemisahan **Dev Cycle** vs **QA & Fix Cycle** di evaluasi internal.
  - **Antre tidak dihitung sebagai delay**, tetapi wajib ditampilkan: **Antre Dev** (`To Do` → `In Progress`) dan **Antre Uji** (`QA Review` → `TESTING PROGRESS`), mis. `sempat antre 1 hari kerja`.
  - **Status per tahap (otomatis di halaman):** `Hari ke-N dari M`, `Hari terakhir`, `Delay N hari`, `Selesai N/M hari` (lebih cepat / lebih lama), `Antre N hari kerja`, `Dijeda`. Jika estimasi belum ditetapkan, tampil `Berjalan hari ke-N` / `Selesai dalam N hari kerja`.
  - **Estimasi ke End User** = Est. Dev + Est. Uji (antre ditampilkan terpisah). Est. Dev dan Est. Uji **dikunci** saat dikomunikasikan.
  - **Penetapan Est. Dev / Est. Uji:** *(belum diputuskan — konfirmasi `@yemimatifani` siapa yang menetapkan, QA atau Dev)*. Sebelum ditetapkan, halaman menampilkan `Belum diestimasi`.
  - **Jeda estimasi:** saat request berstatus `Pending Discussion`, atau saat tahap tertahan menunggu input end user (mis. contoh format Excel), clock tahap tersebut **dijeda** (`⏸ Dijeda, menunggu user`) sampai jawaban final. Keterangan jeda ditulis di kolom Catatan / pesan status.
- **Catatan Antrean Uji (wajib jika relevan):** bila card sudah masuk `QA Review` tetapi tester masih menangani prioritas lain di atasnya, tampilkan catatan transparan (mis. `⏳ Antrean uji: Dev sudah selesai, tester masih fokus ke prioritas di atasnya. Estimasi uji baru dihitung saat uji benar-benar dimulai`) agar ekspektasi user tetap terjaga.
- **Recount Prioritas:** setiap kali ada request yang naik ke blok `Released` / `Siap Release`, urutkan ulang nomor prioritas aktif mulai dari `#1` tanpa lompatan nomor.
- **Belum mulai (`Under Review` / `On Queue` / `To Do`):** tahap Dev tampil `Antre sejak {tanggal}` / `Belum mulai`, tanpa tanggal start; estimasi dihitung sejak tahap benar-benar mulai.
- **Siap rilis = card origin `RE-OPEN` tidak dihitung sebagai pekerjaan tersisa** bila card lanjutannya (Relates, biasanya terbit saat RE-OPEN) sudah `Done` semua dan semua skenario uji `Done`. Cek per request: abaikan card origin `RE-OPEN`, lihat card lanjutan + TC. Request seperti ini masuk section **Siap rilis** (bukan antrean prioritas), lalu nomor prioritas aktif dihitung ulang dari `#1`. Teks ke end user tidak menyebut istilah `RE-OPEN` (contoh kasus: RQ-00960, ETM-17935 → ETM-18188, 18/12/2026).
- **Struktur halaman publik (sejak 18/12/2026):** hero 3 angka (total / sedang dikerjakan IT / menunggu jawaban user), daftar isi sticky, `Summary Update Progress {tanggal}`, section `Released hari ini` (dinamis, tampil hanya di tanggal rilis; kosong = disembunyikan), section `Siap rilis` (menunggu konfirmasi rilis), request berjalan per prioritas, request menunggu user (umur dihitung `N bulan N hari lalu` di browser), catatan meeting. Label kolom pengusul = **Requestor**.
- **Bahasa ke End User / QA:** gunakan bahasa operasional sehari-hari (non-teknis); jangan cantumkan nama field teknis (`customfield_*`, JQL, dll.).

---

## 3. Status Jira RQ & Kriteria Perubahan

Status request dibaca dan diubah pada issue project **RQ**. Nama di webhook memakai `Pending Discussion`; di Jira status itu tertulis `PENDING DISCUSSION`. Aturan kapan status boleh berubah tetap mengikuti kriteria di bawah. Sinkron otomatis dari card ETM mengikuti workflow **`OlshopERP | Jira Events Monitor`** (`ZvaT4E7rfjNVyeot`), yang sekarang menulis ke RQ, bukan Lark:

| Field update webhook | Isi |
|---|---|
| `requestNumber` | Key RQ (`RQ-36`) atau nomor lama (`RQ-00980`) |
| `recordId` | Boleh diisi jika key tidak ada. Untuk request baru, `recordId` bisa sama dengan key RQ atau ID Request internal. Jangan pakai ini sebagai nomor yang disebut ke user |
| `status` | Salah satu: `Under Review`, `Pending Discussion`, `On Queue`, `In Progress`, `Testing Ongoing`, `Released`, `Rejected`, `Cancelled` |
| `notes` | Ditulis ke custom field **Notes** di issue RQ, bukan ke komentar Jira |
| `notesMode` | `append` (default) atau `replace` |

| Status | Arti & Kriteria | Siapa / Kapan mengubah |
|---|---|---|
| `Under Review` | Baru masuk, belum diputuskan | Otomatis saat submit |
| `Pending Discussion` | Ada card aktif berstatus `Pending Discussion` atau menunggu jawaban end user / keputusan | Otomatis (Jira Events Monitor) atau agent via `update` + Notes |
| `On Queue` | Semua card aktif berstatus `To Do` | Otomatis (Jira Events Monitor) atau agent via `update` |
| `In Progress` | Ada card aktif berstatus `In Progress` / `OTW DEV` / `QA Review` / `Testing Progress` / `Blocked`, atau campuran `To Do` + `Done` | Otomatis (Jira Events Monitor) atau agent via `update` |
| `Released` | **Ready to Release:** semua card Jira aktif sudah terminal (`Done`/`Cancelled`/`Closed`/`RE-OPEN`) **dan** minimal ada 1 card `Done` — jika masih ada card `RE-OPEN` namun card lainnya sudah `Done`, tetap sudah boleh masuk kategori Ready to Release (karena tetap melalui gate konfirmasi ke prompter). **Tidak auto-set `Released`** — wajib lewat gate konfirmasi (tombol **RELEASE GATEKEEPER** oleh `@yemimatifani` atau konfirmasi eksplisit prompter ke agent). Pada pesan Release Gatekeeper tersedia 2 tombol khusus `@yemimatifani`: `🚀 Release to User` (ubah issue RQ → `Released` + kirim notif ke `thread 10810`) dan `✅ Notif Sudah Dikirim` (ubah issue RQ → `Released` + edit pesan tanpa kirim notif ulang ke `10810` agar tidak dobel dengan agent). | Tombol Release Gatekeeper (`@yemimatifani` only) atau agent setelah konfirmasi eksplisit prompter |
| `Rejected` / `Cancelled` | Request ditolak atau dibatalkan atas keputusan prompter/tim | Agent via `update` + Notes + kirim notif ke `thread 10810` (§4) |

---

### Urutan Wajib Saat Release / Rejected / Cancelled (1 paket berurutan)

Berlaku saat agent yang mengirim notifikasi (bukan tombol Release Gatekeeper):

1. **Konfirmasi prompter** sudah eksplisit (lihat guardrail §4).
2. **Update status issue RQ dulu** via `olshoperp-request-agent` (`action: "update"`, `requestNumber` = key RQ, `status: "Released"` atau `"Rejected"` / `"Cancelled"`, `notes` berisi alasan/stempel agent). **Pastikan response `ok: true`.** Jika gagal → STOP, jangan kirim notifikasi.
3. **Baru kirim notifikasi Telegram** ke `thread 10810` (`chat_id: -1002223489920`).
4. **Pesan internal Release Gatekeeper** (jika masih ada): `@yemimatifani` klik **`✅ Notif Sudah Dikirim`** agar pesan internal tertutup tanpa kirim notif dobel ke grup onboarding.
5. Jika langkah 3 gagal, status issue RQ **tetap** `Released` dan laporkan ke prompter untuk kirim ulang (jangan rollback tanpa instruksi).

> Jika notif dikirim via tombol **`🚀 Release to User`**, status issue RQ sudah otomatis diubah oleh workflow `OlshopERP | Jira Events Monitor`, jadi agent tidak perlu update lagi.

#### Keputusan Wajib Sebelum Kirim Notif `Released`: Perlu Supademo atau Tidak?

Tidak semua `RQ-xxxxx` perlu dibuatkan Interactive User Guide (Supademo). Agent **wajib memutuskan terlebih dahulu** (dan sampaikan ke prompter di draf pesan) menggunakan matriks berikut:

| Kategori Request | Ciri Utama | Contoh | Keputusan |
|---|---|---|---|
| **Menu / Modul Baru** | User belum familiar dengan layout, filter wajib, & arti tiap kolom | *Inventory Report* (`RQ-00973`) | **Wajib Supademo** |
| **Multi-step / Bulk Flow** | Ada beberapa tahap klik berurutan (filter → preview → bulk action → process/audit log) | *Bulk Update Sales Order* (`RQ-00961`) | **Disarankan Supademo** |
| **Aturan UI Non-Obvious** | Kondisi awal kosong sebelum filter dipilih, batas range tanggal, atau toggle/modal khusus | Max 31 hari & wajib pilih gudang | **Disarankan Supademo** |
| **Redesign / Pindah Posisi UI** | Alur/letak tombol berubah signifikan dari kebiasaan user lama | Aksi dipindah ke tab/drawer baru | **Opsional** *(nilai risiko user bingung)* |
| **Bug Fix / Performa / Backend / Tweak Minor** | Fix error/kalkulasi, cron/API, atau tambah 1–2 kolom/dropdown sederhana yang langsung kebaca | Fix margin / optimasi query / tambah kolom | **Tidak perlu Supademo** — cukup poin teks |

> **Tes 10 Detik:** *"Jika fitur dirilis tanpa panduan visual, apakah user berisiko tanya cara pakainya atau mengira tampilan normal (mis. halaman awal kosong) sebagai bug?"* → **Ya** = buat Supademo; **Tidak** = cukup template standar tanpa baris `📖 Panduan Penggunaan`.
>
> **Jika memakai Supademo:** Upload aset `.webp` + `{slug}-storyboard.json` ke Google Drive `1Hiz69eiKqJnw4BzgRmD09RzvlulzAdKl/{slug}/`, update `registry.json` (`1f-Kvl3GJm1u9ZitZ72HTcu3m-Sdo6oMY`) in-place, dan mirror `storyboard.json` ke `olshoperp/docs/qa-docs/_meta/interactive-guides/{slug}/storyboard.json` (nol binary di Git; ikuti `olshoperp/.cursor/rules/28-interactive-guides-supademo.mdc`). Default link release ke `thread 10810` adalah **`https://n8n.olshoperp.com/webhook/guides/{slug}`** — **pastikan URL sudah live `HTTP 200` + gambar tampil bersih** sebelum dikirim (jangan buat workflow n8n baru per menu dan jangan kirim link `staging` ke grup end-user tanpa instruksi eksplisit).

---

## 4. Routing Topic Telegram Wajib

Semua komunikasi ke end user / requestor terkait Request User pada grup utama (`chat_id: -1002223489920`) **wajib** mengikuti routing berikut:

| Konteks Pengiriman | Link Topic Wajib | `chat_id` | `message_thread_id` | Aturan Khusus |
|---|---|---|---|---|
| **Notifikasi fitur sudah `Released` & siap dicoba** | `https://t.me/c/2223489920/10810` | `-1002223489920` | `10810` | **Wajib** mention `@requestor`, sebutkan nomor `RQ-xxxxx`, nama menu, dan ringkasan singkat fitur yang sudah bisa dicoba. |
| **Notifikasi request `Rejected` / `Cancelled`** | `https://t.me/c/2223489920/10810` *(topic Request Complete)* | `-1002223489920` | `10810` | **Wajib** mention `@requestor`, sebutkan nomor `RQ-xxxxx`, nama menu, status (`Rejected`/`Cancelled`), dan alasan singkatnya. |
| **Diskusi requirement / kirim pertanyaan ke end user atau requestor** | `https://t.me/c/2223489920/180` | `-1002223489920` | `180` | **Wajib** mention `@requestor`, sebutkan `RQ-xxxxx`, dan tulis pertanyaan konkret/poin keputusan yang dibutuhkan. |
| **Summary report progress request** | `https://t.me/c/2223489920/10810` *(default)* | `-1002223489920` | `10810` *(default)* | **Kecuali** prompter memberikan link Telegram khusus — jika ada link khusus dari prompter, kirim ke link khusus tersebut. Sertakan link permanen `https://n8n.olshoperp.com/webhook/outstanding-requests`. |

### Guardrail Pengiriman Pesan (Wajib)
- **Konfirmasi sebelum kirim:** Agent **wajib meminta konfirmasi** ke prompter (tampilkan draf pesan + target topic) sebelum mengirim pesan ke topic `10810` / `180`, **kecuali** prompter sudah secara eksplisit memerintahkan pengiriman pada prompt sesi tersebut.
- **Anti-salah kamar:** Jangan kirim diskusi requirement ke `10810`, dan jangan kirim pengumuman `Released` atau summary report rutin ke `180`.
- **Mention wajib dicocokkan** ke tabel mapping; mention username yang tidak tervalidasi tidak boleh dikirim.
- **Bot tidak bisa membaca riwayat chat lama.** Agent hanya bisa memakai pesan yang diberikan di prompt atau yang sudah tercatat di Jira RQ / Jira ETM.

---

## 5. Template Pesan Ringkas

### A. Notifikasi `Released` (`thread 10810`)

Gunakan struktur dasar berikut, lalu sesuaikan blok **opsional** `⏱️` *(Estimasi vs Aktual — hanya jika request memiliki estimasi awal tercatat)* dan `📖` *(Supademo — hanya jika memenuhi kriteria Supademo di §3)*:

```text
Halo @{requestor} 👋

Request {RQ-xxxxx} ({Nama Menu}) — {Ringkasan singkat fitur} sudah **Released** dan sudah bisa dicoba.

Yang sudah tersedia:
• {Poin singkat perilaku/fitur yang bisa langsung dipakai}

⏱️ {Baris Estimasi vs Aktual — OPSIONAL, pilih salah satu kondisi di bawah jika punya estimasi awal}
📖 Panduan Penggunaan: https://n8n.olshoperp.com/webhook/guides/{slug}   *(OPSIONAL — hanya jika perlu Supademo & sudah live HTTP 200)*

Jika ada kendala atau feedback setelah dicoba, silakan info di sini ya. Terima kasih!
```

**Panduan pengisian baris `⏱️` (Estimasi Awal vs Aktual Selesai):**
*Hitung durasi aktual `{X}` hari kerja dari tanggal **`Start IT`** (card kerja non-TC pertama masuk `In Progress`) sampai tanggal **`Released`** (dikurangi masa jeda `Pending Discussion` bila ada), lalu bandingkan dengan `{Y}` estimasi awal yang pernah dikomunikasikan. **Jika request tidak memiliki estimasi awal (mis. ad-hoc/hotfix), hapus baris `⏱️` — jangan mengarang estimasi.***

| Kondisi Realisasi | Contoh Kalimat di Notifikasi `Released` |
|---|---|
| **Lebih cepat dari estimasi** (`X < Y`) | `⏱️ Selesai dalam {X} hari kerja — lebih cepat {Y-X} hari dari estimasi awal ({Y} hari kerja, mulai Dev {DD/MM/YYYY}).` |
| **Sesuai estimasi** (`X = Y`) | `⏱️ Selesai sesuai estimasi awal ({Y} hari kerja, mulai Dev {DD/MM/YYYY}).` |
| **Lebih lama dari estimasi** (`X > Y`) | `⏱️ Selesai dalam {X} hari kerja dari estimasi awal ({Y} hari kerja, mulai Dev {DD/MM/YYYY}) — sedikit lebih lama karena {alasan operasional yang faktual & netral}.` |

**Panduan memilih alasan jika penyelesaian lebih lama dari estimasi (`X > Y`):**
- **Wajib faktual, transparan, berfokus pada kualitas/keamanan data, dan tidak menyalahkan tim mana pun:**
  - *Temuan / validasi QA tambahan:* `"memerlukan pengecekan & penyesuaian edge case tambahan saat pengujian QA agar data/perhitungan tetap akurat."`
  - *Penyesuaian aturan / scope di tengah jalan:* `"ada penyesuaian tambahan aturan bisnis/kebutuhan yang ikut diselaraskan selama pengerjaan."`
  - *Jeda diskusi kebutuhan (`Pending Discussion`):* `"pengerjaan sempat terjeda sementara menunggu konfirmasi detail alur/keputusan operasional."`
  - *Dampak ke modul / menu terkait:* `"perlu penyesuaian tambahan pada modul terkait ({nama menu}) agar sinkronisasi datanya aman."`
  - *Antrean urgent operasional paralel:* `"tim sempat menangani perbaikan kendala operasional yang bersifat urgent secara paralel."`
- **Dilarang keras** menyebut istilah teknis internal (`card RE-OPEN`, `bug query`, dll.) atau kalimat menyalahkan individu/tim Dev/QA/user.

### B. Diskusi Requirement / Pertanyaan (`thread 180`)
```text
Halo @{requestor} 👋

Terkait request {RQ-xxxxx} ({Nama Menu}), tim IT butuh konfirmasi singkat sebelum lanjut pengerjaan:
1. {Pertanyaan konkret 1}
2. {Pertanyaan konkret 2}

Terima kasih!
```

### C. Summary Report Progress (`thread 10810` atau link khusus prompter)
```text
Update progres Outstanding Requests per {DD/MM/YYYY HH:mm} WIB:

• {Ringkasan highlight perubahan utama P1–P5 / card baru}

Detail lengkap dapat diakses kapan saja melalui link permanen berikut (cukup refresh untuk melihat update terbaru):
https://n8n.olshoperp.com/webhook/outstanding-requests
```

---

## 6. Penanganan Error Webhook & Catatan Ruang Lingkup

### Penanganan Error Webhook (`olshoperp-request-agent`, `olshoperp-agent-submit`, n8n publish)
- **HTTP `400` / `404` (payload/data tidak valid atau tidak ketemu):** **jangan retry**. Langsung berhenti dan laporkan field yang kurang/salah ke prompter.
- **Timeout / HTTP `5xx` (gangguan server/jaringan):** **maksimal 2x retry** dengan jeda **3–5 detik**. Jika tetap gagal → **STOP** dan laporkan error terakhir ke prompter.
- **Jangan lanjut ke langkah berikutnya** (mis. jangan kirim notifikasi Telegram `Released` atau summary report) jika update issue RQ atau update halaman n8n belum berhasil (`HTTP 200`).
- **Halaman publik outstanding adalah snapshot HTML.** Sebelum mengutip angka ke user, bandingkan dengan `action: "list"`. Jika halaman lebih lama dari data RQ, pakai data list dan perbarui halaman dulu. Jangan anggap snapshot lama sebagai data live.

### Ruang Lingkup & Catatan Terbuka
- **Mapping Dev ↔ Jira:** konflik `accountId` di [`telegram-username-mapping.md`](./telegram-username-mapping.md) §3 dibiarkan dulu — **jangan** dipakai untuk auto-assign Jira sebelum diverifikasi.
- **Notulen meeting:** di luar ruang lingkup alur ini (tetap dikelola di Notion).

---

## 7. Checklist Sebelum Selesai

- [ ] Gate auto-submit terpenuhi (requirement final, konfirmasi prompter, tidak ada duplikat)
- [ ] `requestor` ditentukan lewat aturan §2A dan tervalidasi di tabel mapping (atau sudah dikonfirmasi prompter)
- [ ] `topicId` untuk submit sudah diisi eksplisit
- [ ] Data Jira RQ (`action: "list"`, `source: "jira-rq"`) & card ETM (key RQ, `recordId` lama, atau Relates) sudah sinkron
- [ ] Nomor yang dilaporkan adalah key RQ, bukan nomor lama `RQ-009xx`, kecuali sedang menjelaskan riwayat migrasi
- [ ] Estimasi durasi awal di HTML tidak diperkecil
- [ ] Workflow n8n `dc6omwU5DFezi3AF` sudah di-update & terverifikasi `HTTP 200`
- [ ] Tabel Registry di `docs/qa/n8n-public-html-artifacts.md` (`Last Updated`) sudah diperbarui
- [ ] Pengiriman Telegram mengikuti routing `10810` / `180` (atau link khusus prompter), mention sudah tervalidasi, dan sudah mendapat izin/instruksi eksplisit prompter
- [ ] *(Keputusan Supademo)* Sudah dinilai memakai matriks §3; **jika** perlu Supademo: guide terdaftar di Drive `registry.json` (`1f-Kvl3GJm1u9ZitZ72HTcu3m-Sdo6oMY`), URL `https://n8n.olshoperp.com/webhook/guides/{slug}` terverifikasi `HTTP 200` + gambar tampil bersih (bukan link staging), dan `storyboard.json` ter-mirror di Git; **jika** tidak perlu Supademo: baris `📖` dihapus dari notif `Released`
- [ ] *(Baris Estimasi vs Aktual di notif `Released`)* Jika request memiliki estimasi awal, durasi aktual dihitung dari `Start IT` (minus jeda `Pending Discussion`), dan jika lebih lama sudah memakai alasan faktual & non-teknis sesuai §5A (jika tidak ada estimasi awal, baris `⏱️` dihapus)
