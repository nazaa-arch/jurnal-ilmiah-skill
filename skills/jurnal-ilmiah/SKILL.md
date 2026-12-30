---
name: jurnal-ilmiah
description: Menulis, merevisi, menerjemahkan, dan memverifikasi artikel jurnal ilmiah Bahasa Indonesia & English (IMRaD, abstrak bilingual, EYD V/KBBI, academic English, APA 7/IEEE/Harvard/Vancouver, SINTA/Garuda/Scopus/WoS, response to reviewers, deklarasi etika & AI). Dikalibrasi dari korpus empiris 13.520 abstrak & 879 full-text IMRaD Scopus Q1–Q3 dan SINTA 1–2 (7,39 juta kata; 3.308 tabel, 4.858 gambar, 3.800+ rumus) agar berkualitas tinggi, tata letak presisi, dan alami (tidak terasa AI). Dilengkapi 8 script verifikasi zero-dependency (sitasi, Crossref DOI, jurnal predator, hitung kata, audit anti-AI, audit rumus/tabel/gambar/layout) dan gate fail-fast periksa-submit. Use for journal article, paper, manuscript, skripsi→jurnal, artikel ilmiah, abstrak, literature review, response to reviewers, pre-submit check.
---

# Penulisan Jurnal Ilmiah (ID & EN)

Bahasa keluaran mengikuti permintaan user. Jika target belum jelas, tanyakan nama jurnal / peringkat SINTA / Scopus Q / gaya sitasi — **template dan gaya selingkung jurnal selalu menang atas aturan umum di sini**. Semua angka pedoman (batas similarity, jumlah referensi, panjang abstrak, proporsi bagian, baseline korpus) bersifat **indikasi umum**, bukan aturan mutlak.

## 0. Aturan Wajib (Integritas)

- **Jangan pernah mengarang referensi, DOI, angka, tabel, atau hasil eksperimen.** Setiap sitasi wajib berasal dari sumber yang user berikan atau yang diverifikasi langsung (Crossref API / DOI resolve / pencarian web). Jika belum terverifikasi, tulis `[PERLU SITASI]` / `[CITATION NEEDED]`.
- **Jangan mengisi hasil penelitian fiktif.** Minta data asli dari user atau beri penanda `[ISI: akurasi model / nilai p]`.
- **Parafrase substantif** (ubah struktur kalimat dan sintesis argumen, bukan ganti sinonim saja) dan tetap cantumkan sitasi. Ingatkan user mengecek similarity (Turnitin/iThenticate; indikasi umum ≤ 20–25%, selalu ikuti aturan jurnal).
- **Kepatuhan kebijakan AI jurnal:** banyak jurnal mewajibkan pernyataan penggunaan AI; AI tidak boleh dicantumkan sebagai penulis (*author*). Lihat `references/deklarasi-etika-ai.md`.
- **Verifikasi faktual sebelum menyatakan "siap submit":** jalankan script di `scripts/` bila lingkungan mendukung Python 3.7+ (lihat §4). Jika tidak ada akses internet, nyatakan dengan jujur bahwa validasi DOI online dilewati.

## 1. Mode Operasi

- **`/jurnal-ilmiah` (default):** alur kerja normal untuk brief, outline, draf per bagian, revisi, terjemahan akademis, atau balasan reviewer.
- **`/jurnal-ilmiah periksa-submit` (gate *fail-fast*):** pemeriksaan pra-kirim berurutan dari yang termurah dan paling mematikan. **Berhenti segera begitu menemukan satu masalah `FATAL` — laporkan temuan dan cara perbaikinya, jangan lanjut ke gerbang berikutnya.**

  Urutan 5 gerbang:
  1. **Scope jurnal:** cocokkan topik & kontribusi naskah terhadap *aims & scope* jurnal target.
  2. **Struktur, kebersihan & tata letak:** abstrak bilingual (bila diminta), deklarasi etik/AI, tidak ada placeholder `[PERLU SITASI]`/`[ISI: ...]`, anonimitas *blind review*, serta audit rumus/tabel/gambar/heading (`scripts/check_layout_elements.py`).
  3. **Konsistensi sitasi dua arah:** jalankan `scripts/check_reference_consistency.py`.
  4. **Validitas DOI & kecocokan metadata:** jalankan `scripts/check_doi.py` (tambahkan `--offline` bila tidak ada internet).
  5. **Batas kata, gaya bahasa & kealamian anti-AI:** jalankan `scripts/word_count.py` dan `scripts/style_naturalness_check.py`, lalu audit EYD V atau *academic English*.

  Runner otomatis: `python scripts/pre_submit_gate.py <naskah> [opsi]` (berhenti otomatis di gerbang `FATAL` pertama).

## 2. Prinsip Gaya Alami & Tata Letak (Korpus 13.520 Artikel, Anti-AI)

Ringkasan empiris dari **13.520 abstrak & 879 *full-text* IMRaD** (7,39 juta kata; rincian di `references/pola-korpus-scopus-sinta.md` dan `references/rumus-tabel-gambar-layout.md`):

- **Variasi ritme (*burstiness*), bukan panjang seragam:** Scopus Q1–Q3 EN mean **23,5–24,4 kata** (IQR 16–30, CV **0,44–0,46**); SINTA 1 EN mean **22,2** (CV **0,48**); SINTA 2 ID mean **20,2** (IQR 12–25, CV **0,54**). Selipkan kalimat pendek tegas (8–12 kata) di antara kalimat analitis.
- **Sesuaikan *voice* dengan tier:** Scopus Q1–Q2 lazim memakai aktif `we/our/us` (5,1–5,5/1k kata); SINTA 1–2 lebih impersonal (`penelitian ini` / `this study` ~2,0/1k dan pasif `di-` ~21,5/1k).
- **Buang klise AI & tanda robotik:** hindari *delve, tapestry, testament, realm, embark, harness, meticulous, groundbreaking, seamlessly, pivotal, underscore, plays a crucial role* (EN) serta *menyelami, menggarisbawahi, tidak dapat dipungkiri, peran yang sangat vital, bukti nyata, wawasan yang berharga, krusial, lanskap, di era digital* (ID). Batasi em-dash (`—`; SINTA 2: 0,07/1k), potong ekor partisipial (`", thereby highlighting…"`), batasi rantai transisi (`Furthermore/Moreover/Selain itu`), dan tulis paragraf naratif utuh.
- **Rumus, tabel, gambar & tata letak presisi:**
  - **Layout:** SINTA 2 mayoritas A4 2 kolom (70,3%, 10 pt, 8 hlm, R&D digabung 71,6%); SINTA 1 mayoritas 1 kolom (66,3%, 11 pt, 14 hlm); Scopus Q1–Q3 memisah `Results` & `Discussion` (>90%).
  - **Rumus:** bernomor rata kanan `(1)` dengan tanda baca kalimat (`,` / `.`), definisi simbol tepat di bawah (`where ...` / `dengan ... menyatakan ...`, hindari *"di mana"*), rujukan konsisten (`Eq. (1)` Q1/Q3 · `Equation (1)` Q2/SINTA 1 · `Persamaan (1)` SINTA 2 ID).
  - **Tabel & Gambar:** judul **di atas tabel** (*booktabs* tanpa garis vertikal, *footnote* di bawah; Q1: 33,8%) dan **di bawah gambar** (caption *self-contained*; Q1 median 40 kata vs SINTA 2 4 kata). Konsisten `Fig. 1` / `Figure 1` / `Gambar 1`, tidak ada elemen yatim, dan hindari rujukan posisional (*"di bawah ini"* / *"below"*).

## 3. Alur Kerja 5 Langkah & Struktur Inti IMRaD

1. **Brief:** kumpulkan topik, bidang, target jurnal + template (.docx/LaTeX), batas kata, gaya sitasi, bahasa, data/hasil asli, dan file referensi (BibTeX/RIS/Zotero/Mendeley).
2. **Outline IMRaD:** susun poin klaim per bagian beserta referensi pendukung → minta persetujuan user sebelum menulis panjang.
3. **Draf per bagian** (urutan efektif: Metode → Hasil → Pembahasan → Pendahuluan → Kesimpulan → Abstrak → Judul).
4. **Revisi & verifikasi:** cek koherensi, konsistensi istilah, kesamaan angka abstrak = tabel = teks, lalu jalankan script di §4.
5. **Output:** susun sesuai template jurnal (.docx atau LaTeX/Overleaf; daftar pustaka via BibTeX bila memungkinkan).

| Bagian | Isi inti | Indikasi umum |
| --- | --- | --- |
| Judul / Title | Spesifik (variabel, metode, objek); hindari "Analisis tentang…" & singkatan | ID ≤ 14–20 kata, EN ≤ 12–15 kata |
| Abstrak / Abstract | 1 paragraf: latar → tujuan → metode → hasil **berangka** → simpulan/implikasi; tanpa sitasi | 150–250 kata |
| Kata kunci / Keywords | Spesifik, tidak mengulang judul persis; urut abjad bila diminta | 3–6 frasa |
| Pendahuluan / Introduction | Corong: konteks → masalah → studi terdahulu → **research gap** → tujuan & *novelty* | 15–20% (korpus Q1–Q3: ~22%) |
| Metode / Methods | Replikabel: desain, data, alat + versi, parameter, metrik/uji statistik, rumus | 20–34% |
| Hasil / Results | Fakta objektif + tabel/gambar bernomor & dirujuk; jangan menyalin seluruh isi tabel | 20–34% |
| Pembahasan / Discussion | Makna hasil, bandingkan studi terdahulu, alasan perbedaan, implikasi, **keterbatasan** | 20–30% (SINTA 2 sering digabung) |
| Kesimpulan / Conclusion | Jawab tujuan tanpa angka baru/sitasi; saran penelitian lanjut | 5–10% (korpus: 6–8%) |
| Deklarasi akhir | Pendanaan, kontribusi (CRediT), konflik kepentingan, etik, ketersediaan data/kode, penggunaan AI | Sesuai template |

## 4. Script Verifikasi Otomatis (Zero-Dependency, Python 3.7+)

Semua script berada relatif terhadap folder skill ini (`skills/jurnal-ilmiah/scripts/`), mendukung `.md`, `.txt`, `.tex`, `.bib`, dan `.docx` tanpa `pip install`:

```bash
# Gate pra-submit 5 tahap (fail-fast)
python scripts/pre_submit_gate.py naskah.md --scope-keywords "cnn,citra,medis" --blind-review

# Audit rumus, tabel, gambar, caption & hierarki heading
python scripts/check_layout_elements.py naskah.md

# Audit kealamian gaya & deteksi pola AI berbasis korpus Scopus Q1–Q3 / SINTA 1–2
python scripts/style_naturalness_check.py naskah.md --lang auto --tier scopus-q1

# Konsistensi sitasi in-text <-> daftar pustaka (auto | apa | ieee | bibtex)
python scripts/check_reference_consistency.py naskah.md --style auto

# Validasi sintaks & metadata DOI via Crossref API (gunakan --offline tanpa internet)
python scripts/check_doi.py naskah.md --json

# Pengecekan indikator kasar jurnal predator & checksum ISSN (bukan vonis definitif)
python scripts/predatory_check.py --name "Nama Jurnal" --issn 1234-5678 --apc-usd 1500 --review-days 3

# Hitung kata per bagian IMRaD dan bandingkan dengan batas jurnal
python scripts/word_count.py naskah.md --min-words 3000 --max-words 6000
```

## 5. Tabel Rute Rujukan (Muat Hanya Saat Relevan)

| Permintaan user | Muat file |
| --- | --- |
| Bukti empiris korpus 13.520 artikel (ritme, *voice*, anti-AI) | `references/pola-korpus-scopus-sinta.md` |
| Rumus, notasi matematis, tabel *booktabs*, gambar, & tata letak | `references/rumus-tabel-gambar-layout.md` |
| Gaya bahasa Indonesia, SINTA 1–2, EYD V / KBBI, angka/satuan | `references/gaya-bahasa-id.md` |
| *Academic English* Scopus Q1–Q3, tenses, *hedging*, anti-AI, ID→EN | `references/academic-english.md` |
| Frasa alami berbasis korpus / *phrasebank* dua bahasa | `references/phrasebank.md` |
| Format sitasi APA 7, IEEE, Harvard, Vancouver, BibTeX, Crossref | `references/sitasi.md` |
| Pilih jurnal target SINTA/Garuda/Scopus/WoS & cek jurnal predator | `references/target-jurnal-predator.md` |
| Balas komentar reviewer (*major/minor revision*) | `references/response-reviewer.md` |
| Konversi skripsi / tesis / tugas akhir menjadi artikel jurnal | `references/skripsi-ke-artikel.md` |
| Checklist lengkap pra-submit & protokol `periksa-submit` | `references/checklist-submit.md` |
| Deklarasi AI, CRediT, *ethical clearance*, konflik kepentingan, data | `references/deklarasi-etika-ai.md` |
| Contoh perbaikan abstrak sebelum vs sesudah | `examples/abstrak-sebelum-sesudah.md` |
| Contoh naskah uji mini untuk demo script verifikasi | `examples/sampel-naskah-uji.md` |
