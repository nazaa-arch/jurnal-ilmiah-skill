# Changelog

Semua perubahan penting pada skill ini dicatat di sini.
Format mengikuti [Keep a Changelog](https://keepachangelog.com/id-ID/1.1.0/) dan penomoran [Semantic Versioning](https://semver.org/lang/id/).

## [Unreleased]

## [2.2.0] - 2026-12-31

### Ditambahkan
- **Ekspansi korpus empiris ke 13.520 artikel abstrak unik (+10.700 artikel baru) & 879 *full-text* IMRaD** (7.393.426 kata total, 93 jurnal unik, 3.308 tabel, 4.858 gambar, 3.800+ persamaan bernomor, dan 262 PDF OJS SINTA 1–2).
- **Panduan baru `skills/jurnal-ilmiah/references/rumus-tabel-gambar-layout.md`:** standar empiris penulisan rumus, tabel *booktabs*, gambar multi-panel & *self-contained caption*, serta tata letak halaman/kolom/font/proporsi IMRaD.
- **Script baru `skills/jurnal-ilmiah/scripts/check_layout_elements.py` (zero-dependency):** mengaudit penomoran, elemen yatim, rujukan putus, posisi caption tabel, konsistensi `Fig.`/`Figure` & `Eq.`/`Equation`, rujukan posisional (`below`/`di bawah ini`), `"di mana"` setelah rumus, dan hierarki heading.
- **Unit tests baru `tests/test_check_layout_elements.py`** dan smoke test CI di `.github/workflows/ci.yml`.

### Diubah
- Memperbarui `references/pola-korpus-scopus-sinta.md`, `SKILL.md`, `references/gaya-bahasa-id.md`, `references/academic-english.md`, dan `references/checklist-submit.md` dengan temuan korpus 13.520 artikel.
- Integrasi `check_layout_elements.py` ke **Gate 2** pada `scripts/pre_submit_gate.py` sebagai catatan `WARN` (kompatibel mundur dengan *fail-fast* `FATAL`).
- Menaikkan versi `.claude-plugin/plugin.json` ke `2.2.0`.

## [2.1.0] - 2026-12-31

### Ditambahkan
- **Rujukan empiris baru `skills/jurnal-ilmiah/references/pola-korpus-scopus-sinta.md`:** hasil analisis stilometri kuantitatif atas **2.820 abstrak unik (OpenAlex)** dan **350 artikel *full-text* IMRaD** (NCBI PMC JATS XML untuk Scopus Q1–Q3 & PDF OJS untuk SINTA 1–2; total **2.357.078 kata**).
- **Script baru `skills/jurnal-ilmiah/scripts/style_naturalness_check.py` (zero-dependency):** mengaudit variasi panjang kalimat (*burstiness* / CV), klise AI ID & EN, kepadatan em-dash (`—`), ekor partisipial, penumpukan transisi aditif, pembuka paragraf repetitif, dan proporsi *bullet* di prosa.
- **Unit tests baru `tests/test_style_naturalness_check.py`** dan smoke test `style_naturalness_check.py` di `.github/workflows/ci.yml`.

### Diubah
- **Overhaul gaya bahasa anti-AI** pada `SKILL.md`, `references/gaya-bahasa-id.md`, `references/academic-english.md`, `references/phrasebank.md`, `references/checklist-submit.md`, dan `examples/abstrak-sebelum-sesudah.md` agar menyesuaikan ritme, *voice*, dan diksi alami Scopus Q1–Q3 & SINTA 1–2.
- **Integrasi Gate 5** `scripts/pre_submit_gate.py` untuk melaporkan catatan kealamian gaya (`WARN`, tetap menjaga kompatibilitas *fail-fast* pada gerbang `FATAL`).
- Menaikkan versi `.claude-plugin/plugin.json` ke `2.1.0`.

## [2.0.0] - 2026-12-28

### Breaking Changes
- **Restrukturisasi modular (`SKILL.md` → induk ringkas + `references/` + `scripts/` + `examples/`):** pengguna yang menginstal secara manual di `~/.claude/skills/jurnal-ilmiah` atau melalui ZIP di Claude.ai/Desktop **wajib menyalin/meng-zip ulang seluruh folder `skills/jurnal-ilmiah/`** (bukan hanya file `SKILL.md` tunggal seperti di `v1.0.0`). Pengguna plugin marketplace Claude Code (`.claude-plugin/`) tetap kompatibel tanpa instalasi ulang dari nol.

### Ditambahkan
- **Portabilitas lintas-agent:** frontmatter YAML `SKILL.md` kini hanya memuat field generik Agent Skills (`name` dan `description`), lengkap dengan tabel instalasi untuk Claude Code, Claude.ai/Desktop, Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode (`npx skills add`), dan `~/.agents/skills/`.
- **9 file rujukan modular (`skills/jurnal-ilmiah/references/`):** `gaya-bahasa-id.md`, `academic-english.md`, `phrasebank.md`, `sitasi.md`, `target-jurnal-predator.md`, `response-reviewer.md`, `skripsi-ke-artikel.md`, `checklist-submit.md`, dan **`deklarasi-etika-ai.md`** (template bilingual AI disclosure, CRediT, *ethical clearance*, konflik kepentingan, pendanaan, dan ketersediaan data/kode).
- **6 script verifikasi *zero-dependency* Python 3.7+ (`skills/jurnal-ilmiah/scripts/`):**
  - `_text_io.py`: pembaca bersama untuk `.md`, `.txt`, `.tex`, `.bib`, dan `.docx` (via `zipfile` + `ElementTree`).
  - `check_reference_consistency.py`: pemeriksaan sitasi dalam teks ↔ daftar pustaka dua arah (`APA`, `IEEE`, `BibTeX`/`.tex`/`.bib`), duplikat, serta statistik kemutakhiran/DOI.
  - `check_doi.py`: validasi sintaks & resolve metadata DOI via Crossref API (`urllib` bawaan), cross-check tahun/penulis pertama (`METADATA_MISMATCH`), mode `--offline`, dan penanganan *graceful* saat offline.
  - `predatory_check.py`: validasi checksum ISSN ISO 3297 Mod-11, deteksi indikator kasar jurnal predator (non-definitif), dan cek opsional `--online` ke DOAJ API.
  - `word_count.py`: hitung kata per bagian IMRaD (ID & EN, termasuk `Hasil dan Pembahasan`) dan cek batas kata jurnal.
  - `pre_submit_gate.py`: runner 5 gerbang ***fail-fast*** untuk mode `/jurnal-ilmiah periksa-submit` (berhenti di `FATAL` pertama dan menandai gerbang berikutnya `SKIPPED`).
- **2 contoh (`skills/jurnal-ilmiah/examples/`):** `abstrak-sebelum-sesudah.md` dan `sampel-naskah-uji.md`.
- **Unit tests (`tests/`) & GitHub Actions CI (`.github/workflows/ci.yml`)** untuk Python 3.9, 3.11, dan 3.13.

### Diubah
- Memperbarui `SKILL.md` induk dengan alur kerja 5 langkah ringkas, aturan integritas §0 yang diperkuat, mode operasi `/jurnal-ilmiah` vs `/jurnal-ilmiah periksa-submit`, dan tabel rute rujukan.
- Menaikkan versi `.claude-plugin/plugin.json` ke `2.0.0` dan memperbarui deskripsi `.claude-plugin/marketplace.json`.
- Memperbarui `README.md` dengan panduan instalasi lintas-agent dan bagian **Migrasi dari `v1.0.0`**.

## [1.0.0] - 2026-11-22

### Ditambahkan
- Rilis awal skill `jurnal-ilmiah` (Bahasa Indonesia & English).
- Aturan integritas: larangan mengarang referensi, DOI, dan hasil.
- Alur kerja: brief → outline → draf per bagian → revisi → output .docx/LaTeX.
- Struktur IMRaD lengkap dengan proporsi panjang tiap bagian.
- Panduan gaya EYD V/KBBI dan academic English.
- Phrasebank dua bahasa.
- Panduan sitasi APA 7, IEEE, Harvard, Vancouver + verifikasi Crossref.
- Panduan target jurnal SINTA/Garuda dan Scopus/WoS, deteksi jurnal predator.
- Template response to reviewers, checklist sebelum submit, konversi skripsi → artikel.
- Manifest plugin Claude Code (`.claude-plugin/`).

[Unreleased]: https://github.com/nazaa-arch/jurnal-ilmiah-skill/compare/v2.2.0...HEAD
[2.2.0]: https://github.com/nazaa-arch/jurnal-ilmiah-skill/compare/v2.1.0...v2.2.0
[2.1.0]: https://github.com/nazaa-arch/jurnal-ilmiah-skill/compare/v2.0.0...v2.1.0
[2.0.0]: https://github.com/nazaa-arch/jurnal-ilmiah-skill/compare/v1.0.0...v2.0.0
[1.0.0]: https://github.com/nazaa-arch/jurnal-ilmiah-skill/releases/tag/v1.0.0
