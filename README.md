# jurnal-ilmiah-skill — Agent Skill Portabel untuk Penulisan Jurnal Ilmiah (ID & EN)

Skill **lintas-agent** (*Agent Skills* standar generik) untuk menulis, merevisi, menerjemahkan, dan **memverifikasi secara otomatis** artikel jurnal ilmiah dalam **Bahasa Indonesia** dan **English**.

*A portable, modular, and verification-backed Agent Skill for writing, revising, and checking scientific journal articles in Indonesian and English.*

## Apa yang Baru di `v2.2.0`

- **Ekspansi korpus +10.700 artikel baru → total 13.520 abstrak unik & 879 *full-text* IMRaD (7,39 juta kata):** Scopus Q1 (2.880/260), Q2 (2.880/260), Q3 (2.640/97), SINTA 1 (2.350/107), dan SINTA 2 (2.770/155), mencakup **3.308 tabel**, **4.858 gambar**, **3.800+ rumus**, dan **262 PDF OJS** untuk audit tata letak.
- **Rujukan baru `references/rumus-tabel-gambar-layout.md`:** standar empiris penulisan rumus (tanda baca, definisi `where`/`dengan`, rujukan `Eq. (1)`/`Equation (1)`/`Persamaan (1)`), tabel *booktabs* & *footnote*, caption gambar *self-contained* & multi-panel, serta tata letak A4 1/2 kolom & font.
- **Script baru `check_layout_elements.py` (zero-dependency):** mengaudit penomoran, elemen yatim, rujukan putus, posisi caption tabel, konsistensi `Fig.`/`Figure` & `Eq.`/`Equation`, rujukan posisional (`below`/`di bawah ini`), `"di mana"` setelah rumus, dan lompatan hierarki heading; terintegrasi ke **Gate 2** pada `pre_submit_gate.py`.

## Apa yang Baru di `v2.1.0`

- **Kalibrasi empiris korpus nyata (2.820 abstrak + 350 *full-text* IMRaD, 2,36 juta kata):** analisis kuantitatif atas jurnal **Scopus Q1 (580/95)**, **Q2 (580/85)**, **Q3 (540/40)**, **SINTA 1 (500/55)**, dan **SINTA 2 (620/75)** menghasilkan rujukan baru `references/pola-korpus-scopus-sinta.md`.
- **Gaya bahasa alami anti-AI:** pembaruan menyeluruh pada `gaya-bahasa-id.md`, `academic-english.md`, `phrasebank.md`, `SKILL.md`, dan contoh abstrak untuk mengganti pola kaku/klise LLM (*delve, tapestry, krusial, di era digital*, em-dash berlebih, ekor partisipial, rantai transisi mekanis, *bullet list* di prosa) dengan variasi panjang kalimat (*burstiness* CV ≥ 0,40–0,55) dan *voice* sesuai peringkat jurnal.
- **Script baru `style_naturalness_check.py` (zero-dependency):** mengaudit skor kealamian (0–100), *burstiness*, kepadatan klise AI ID/EN, em-dash, ekor partisipial, klaster transisi aditif, pembuka paragraf berulang, serta proporsi *bullet*; terintegrasi ke **Gate 5** pada `pre_submit_gate.py`.

## Apa yang Baru di `v2.0.0`

- **Portabel lintas-agent:** frontmatter YAML `SKILL.md` kini strictly generik (`name` & `description` saja), sehingga jalan di Claude Code, Claude.ai/Desktop, Codex, Cursor, Gemini CLI, GitHub Copilot, dan OpenCode.
- **Modular (hemat token konteks):** `SKILL.md` induk ringkas (~100 baris) selalu dimuat; 9 file rujukan di `references/` dan 2 contoh di `examples/` hanya dimuat saat relevan.
- **Verifikasi otomatis *zero-dependency* (Python 3.7+):**
  - `check_reference_consistency.py` — cocokkan sitasi dalam teks ↔ daftar pustaka dua arah (`APA`, `IEEE`, `BibTeX`/`.tex`/`.bib`).
  - `check_doi.py` — validasi sintaks & resolve DOI via **Crossref REST API** (`urllib` bawaan) + deteksi `METADATA_MISMATCH` (tahun/penulis tidak cocok) + mode `--offline`.
  - `predatory_check.py` — cek indikator kasar jurnal predator & validasi checksum **ISSN ISO 3297** (+ cek opsional `--online` ke DOAJ API).
  - `word_count.py` — hitung kata per bagian **IMRaD** (ID & EN, mendukung `Hasil dan Pembahasan`) lintas `.md`, `.txt`, `.tex`, dan `.docx`.
  - `pre_submit_gate.py` — runner 5 gerbang ***fail-fast*** untuk mode `/jurnal-ilmiah periksa-submit`.
- **Mode *gate* `periksa-submit`:** berhenti seketika pada temuan `FATAL` pertama (scope → struktur/placeholder/blind-review → konsistensi sitasi → DOI → kata & gaya) agar tidak membuang waktu memoles naskah yang gugur sejak awal.
- **Template etika & AI (`references/deklarasi-etika-ai.md`):** deklarasi penggunaan AI (COPE/Elsevier/SINTA), CRediT, *ethical clearance*, konflik kepentingan, pendanaan, dan ketersediaan data/kode.

## Struktur Repositori

```text
jurnal-ilmiah-skill/
├── .claude-plugin/
│   ├── plugin.json                    # v2.0.0 (metadata khusus Claude Code)
│   └── marketplace.json
├── .github/workflows/ci.yml           # CI unittest (Python 3.9, 3.11, 3.13)
├── skills/
│   └── jurnal-ilmiah/
│       ├── SKILL.md                   # Induk ringkas (frontmatter generik)
│       ├── references/                # 11 panduan modular (dimuat sesuai kebutuhan)
│       │   ├── pola-korpus-scopus-sinta.md
│       │   ├── rumus-tabel-gambar-layout.md
│       │   ├── gaya-bahasa-id.md
│       │   ├── academic-english.md
│       │   ├── phrasebank.md
│       │   ├── sitasi.md
│       │   ├── target-jurnal-predator.md
│       │   ├── response-reviewer.md
│       │   ├── skripsi-ke-artikel.md
│       │   ├── checklist-submit.md
│       │   └── deklarasi-etika-ai.md
│       ├── scripts/                   # 8 script Python 3.7+ zero-dependency
│       │   ├── _text_io.py
│       │   ├── check_doi.py
│       │   ├── check_layout_elements.py
│       │   ├── check_reference_consistency.py
│       │   ├── predatory_check.py
│       │   ├── style_naturalness_check.py
│       │   ├── word_count.py
│       │   └── pre_submit_gate.py
│       └── examples/
│           ├── abstrak-sebelum-sesudah.md
│           └── sampel-naskah-uji.md
├── tests/                             # Unit tests (stdlib unittest)
├── README.md
├── CHANGELOG.md
└── LICENSE
```

## Instalasi Lintas-Agent

| Agent / Platform | Perintah / Lokasi Instalasi |
| --- | --- |
| **Claude Code (plugin)** | `/plugin marketplace add nazaa-arch/jurnal-ilmiah-skill` → `/plugin install jurnal-ilmiah@jurnal-ilmiah-skill` |
| **Claude Code (manual)** | Salin seluruh folder `skills/jurnal-ilmiah/` ke `~/.claude/skills/jurnal-ilmiah` |
| **Claude.ai / Claude Desktop** | Zip folder `skills/jurnal-ilmiah/`, unggah di **Settings → Capabilities → Skills** |
| **Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode** | `npx skills add nazaa-arch/jurnal-ilmiah-skill -a codex cursor gemini-cli github-copilot opencode -y` |
| **Folder bersama lintas-agent** | Salin seluruh folder `skills/jurnal-ilmiah/` ke `~/.agents/skills/jurnal-ilmiah` |

## Mode Pemakaian & Script Verifikasi

### Mode bebas (`/jurnal-ilmiah`)
- *"Buatkan outline artikel jurnal SINTA 3 tentang klasifikasi citra dengan CNN"*
- *"Terjemahkan abstrak ini ke academic English dan pastikan angkanya setara"*
- *"Bantu balas komentar reviewer major revision ini dalam bentuk tabel"*
- *"Konversi bab III–V skripsi ini menjadi draf IMRaD 10 halaman"*

### Mode pra-submit *fail-fast* (`/jurnal-ilmiah periksa-submit`)
```bash
# Menjalankan 5 gerbang berurutan dan berhenti di temuan FATAL pertama
python skills/jurnal-ilmiah/scripts/pre_submit_gate.py naskah.md \
  --scope-keywords "cnn,citra,medis" \
  --require-bilingual \
  --blind-review
```

### Script individual (Python 3.7+, mendukung `.md`, `.txt`, `.tex`, `.bib`, `.docx`)
```bash
# 1. Konsistensi sitasi <-> daftar pustaka (auto | apa | ieee | bibtex)
python skills/jurnal-ilmiah/scripts/check_reference_consistency.py naskah.md --style auto

# 2. Verifikasi DOI via Crossref API (tambahkan --offline jika tanpa internet)
python skills/jurnal-ilmiah/scripts/check_doi.py naskah.md --json
python skills/jurnal-ilmiah/scripts/check_doi.py --doi 10.1038/s41586-021-03819-2

# 3. Cek indikator kasar jurnal predator & checksum ISSN (non-definitif)
python skills/jurnal-ilmiah/scripts/predatory_check.py \
  --name "Nama Jurnal" --issn 1234-5678 --apc-usd 1500 --review-days 3

# 4. Hitung kata per bagian IMRaD vs batas jurnal
python skills/jurnal-ilmiah/scripts/word_count.py naskah.md --min-words 3000 --max-words 6000

# 5. Audit kealamian gaya bahasa & deteksi pola AI (Scopus Q1–Q3 / SINTA 1–2)
python skills/jurnal-ilmiah/scripts/style_naturalness_check.py naskah.md --lang auto --tier scopus-q1

# 6. Audit rumus, tabel, gambar, caption & hierarki heading
python skills/jurnal-ilmiah/scripts/check_layout_elements.py naskah.md
```

> **Catatan akses internet:** `check_doi.py` (dan opsi `--online` pada `predatory_check.py`) memerlukan koneksi ke Crossref / DOAJ API. Tanpa internet, gunakan `--offline` (hanya validasi sintaks DOI) — script tetap berjalan tanpa *crash* dan menampilkan peringatan yang jelas.

## Migrasi dari `v1.0.0`

- **Pengguna plugin Claude Code (`/plugin install`):** manifest `.claude-plugin/` tetap dipertahankan — jalankan pembaruan plugin seperti biasa.
- **Pengguna instalasi manual (`~/.claude/skills/` atau ZIP Claude.ai):** hapus salinan lama yang hanya berisi satu file `SKILL.md`, lalu salin/zip **seluruh folder `skills/jurnal-ilmiah/`** (termasuk subfolder `references/`, `scripts/`, dan `examples/`) agar tautan rujukan dan script verifikasi ikut tersedia.

## Pengujian Lokal

```bash
python -m unittest discover -s tests -v
```

> Selalu ikuti template dan gaya selingkung jurnal tujuan. Seluruh angka pedoman (batas similarity, jumlah referensi, panjang abstrak, proporsi IMRaD) bersifat **indikasi umum**.

## Lisensi

MIT
