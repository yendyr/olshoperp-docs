# Alur End-to-End: Request User, Summary Report & Routing Telegram (Agent Playbook)

Panduan end-to-end bagi agent untuk memproses **Request User** dari Lark, menyilang-cek progres pengerjaan di **Jira ETM**, memperbarui **artifact HTML publik permanen** di `n8n.olshoperp.com`, serta mengirim notifikasi / diskusi / summary report ke **topic Telegram yang tepat**.

> **Dokumen terkait:**
> - Playbook & Registry URL HTML permanen: [`docs/qa/n8n-public-html-artifacts.md`](./n8n-public-html-artifacts.md)
> - Spesifikasi payload webhook Lark Request Agent: `.cursor/rules/28-n8n-request-agent-webhooks.mdc`
> - Format & aturan Jira ETM (`customfield_10495`): `.cursor/skills/olshoperp-jira-card/SKILL.md`

---

## 1. Sumber Data & Kunci Relasi

| Sistem | Endpoint / Site | Kunci Relasi | Catatan Penting |
|---|---|---|---|
| **Lark (Request User)** | `POST https://n8n.olshoperp.com/webhook/olshoperp-request-agent` | `recordId` (`rec…`) & `requestNumber` (`RQ-xxxxx`) | Action: `list`, `update`, `submit` |
| **Jira ETM** | `https://erpintegration.atlassian.net` (`cloudId: 44cc9820-3372-4c12-884c-698b1397173c`) | `customfield_10495` (**WAJIB Lark `recordId`**, **BUKAN** `RQ-xxxxx`) | Hanya project **ETM** |
| **Artifact HTML Permanen** | `https://n8n.olshoperp.com/webhook/outstanding-requests` | Workflow n8n `dc6omwU5DFezi3AF` | User cukup refresh 1 URL yang sama |
| **Telegram** | Bot token di `olshoperp/.env` (`TELEGRAM_BOT_TOKEN`) | `chat_id` + `message_thread_id` | Ikuti tabel routing §3 |

---

## 2. Alur End-to-End Agent

```text
[1] Tarik daftar Request aktif dari Lark (webhook action: "list")
       │
       ▼
[2] Cross-check Jira ETM via cf[10495] in (<list recordId>)
    • Pisahkan Card Kerja (issuetype != "Test Case") vs Test Case
    • Abaikan card berstatus "Cancelled" dari pembilang & penyebut
       │
       ▼
[3] (Jika diminta) Sinkronkan status / Notes di Lark (action: "update")
    • Contoh: Release RQ yang sudah Done, atau pindah ke Pending Discussion
       │
       ▼
[4] Perbarui Artifact Lokal & Publish ke URL Permanen n8n
    • Update `scratch/outstanding-requests-enduser.html` (+ snapshot JSON)
    • Kunci estimasi durasi awal — JANGAN diperkecil saat progres maju
    • Update node `Respond HTML` di workflow `dc6omwU5DFezi3AF`
    • Verifikasi HTTP 200 di `https://n8n.olshoperp.com/webhook/outstanding-requests`
       │
       ▼
[5] Kirim Notifikasi / Diskusi / Summary Report ke Topic Telegram (§3)
    • Wajib cek konfirmasi prompter dulu, kecuali sudah eksplisit diminta kirim
```

### Aturan Perhitungan Progres & Estimasi
- **Progres IT** dihitung dari **card kerja non-TC** (`Improvement`, `Error`, `Change Requirement`, `Task`) dan **mengabaikan status `Cancelled`**.
- **Skenario uji (TC)** ditampilkan sebagai informasi pendukung (mis. `57/62 skenario Done`), bukan pengganti status card kerja.
- **Estimasi Durasi Awal (Locked):** estimasi durasi yang sudah dikirim ke end user **tidak boleh diperkecil** ketika progres berjalan cepat — selesai lebih cepat dari estimasi dianggap nilai plus.
- **Bahasa ke End User / QA:** gunakan bahasa operasional sehari-hari (non-teknis); jangan cantumkan nama field teknis (`customfield_*`, JQL, dll.).

---

## 3. Routing Topic Telegram Wajib

Semua komunikasi ke end user / requestor terkait Request User pada grup utama (`chat_id: -1002223489920`) **wajib** mengikuti routing berikut:

| Konteks Pengiriman | Link Topic Wajib | `chat_id` | `message_thread_id` | Aturan Khusus |
|---|---|---|---|---|
| **Notifikasi fitur sudah `Released` & siap dicoba** | `https://t.me/c/2223489920/10810` | `-1002223489920` | `10810` | **Wajib** mention `@requestor`, sebutkan nomor `RQ-xxxxx`, nama menu, dan ringkasan singkat fitur yang sudah bisa dicoba. |
| **Diskusi requirement / kirim pertanyaan ke end user atau requestor** | `https://t.me/c/2223489920/180` | `-1002223489920` | `180` | **Wajib** mention `@requestor`, sebutkan `RQ-xxxxx`, dan tulis pertanyaan konkret/poin keputusan yang dibutuhkan. |
| **Summary report progress request** | `https://t.me/c/2223489920/10810` *(default)* | `-1002223489920` | `10810` *(default)* | **Kecuali** prompter memberikan link Telegram khusus — jika ada link khusus dari prompter, kirim ke link khusus tersebut. Sertakan link permanen `https://n8n.olshoperp.com/webhook/outstanding-requests`. |

### Guardrail Pengiriman Pesan (Wajib)
- **Konfirmasi sebelum kirim:** Agent **wajib meminta konfirmasi** ke prompter (tampilkan draf pesan + target topic) sebelum mengirim pesan ke topic `10810` / `180`, **kecuali** prompter sudah secara eksplisit memerintahkan pengiriman pada prompt sesi tersebut.
- **Anti-salah kamar:** Jangan kirim diskusi requirement ke `10810`, dan jangan kirim pengumuman `Released` atau summary report rutin ke `180`.

---

## 4. Template Pesan Ringkas

### A. Notifikasi `Released` (`thread 10810`)
```text
Halo @{requestor} 👋

Request {RQ-xxxxx} ({Nama Menu}) — {Ringkasan singkat fitur} sudah **Released** dan sudah bisa dicoba.

Yang sudah tersedia:
• {Poin singkat perilaku/fitur yang bisa langsung dipakai}

Jika ada kendala atau feedback setelah dicoba, silakan info di sini ya. Terima kasih!
```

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

## 5. Checklist Sebelum Selesai

- [ ] Data Lark (`action: "list"`) & Jira ETM (`cf[10495]` = Lark `recordId`) sudah sinkron
- [ ] Estimasi durasi awal di HTML tidak diperkecil
- [ ] Workflow n8n `dc6omwU5DFezi3AF` sudah di-update & terverifikasi `HTTP 200`
- [ ] Tabel Registry di `docs/qa/n8n-public-html-artifacts.md` (`Last Updated`) sudah diperbarui
- [ ] Pengiriman Telegram mengikuti routing `10810` / `180` (atau link khusus prompter) dan sudah mendapat izin/instruksi eksplisit prompter
