# Checklist Pra-Submit & Protokol `periksa-submit`

> Gunakan bersama `python scripts/pre_submit_gate.py <naskah>`. Mode **`/jurnal-ilmiah periksa-submit`** bersifat ***fail-fast***: **berhenti di temuan `FATAL` pertama** agar waktu tidak terbuang memoles naskah yang gugur sejak awal (mis. salah scope jurnal).

## 1. Protokol 5 Gerbang (*Fail-Fast*)

| Gate | Pemeriksaan | Jika `FATAL` |
| --- | --- | --- |
| **1. Scope** | Topik & kontribusi sesuai *aims & scope* jurnal target | **BERHENTI.** Sarankan penyesuaian framing atau alternatif jurnal. |
| **2. Struktur, Kebersihan & Tata Letak** | Abstrak bilingual (bila wajib), IMRaD lengkap, tanpa placeholder, anonimitas *blind review*, serta `scripts/check_layout_elements.py` (rumus, tabel, gambar, heading) | **BERHENTI** pada `FATAL`. Lengkapi struktur / hapus placeholder / perbaiki elemen yatim. |
| **3. Konsistensi Sitasi** | `scripts/check_reference_consistency.py` — semua sitasi dalam teks punya entri di daftar pustaka (dan sebaliknya) | **BERHENTI.** Perbaiki sitasi yang hilang atau tidak tercantum. |
| **4. Validitas DOI** | `scripts/check_doi.py` — sintaks valid, resolve Crossref, tahun & penulis cocok | **BERHENTI.** Perbaiki DOI salah/mati atau hapus klaim belum terverifikasi. |
| **5. Batas Kata, Gaya & Kealamian Anti-AI** | `scripts/word_count.py` + `scripts/style_naturalness_check.py` + audit EYD V / *academic English*, konsistensi angka | Laporkan perbaikan akhir sebelum ekspor `.docx` / LaTeX. |

## 2. Checklist Lengkap Sebelum Klik *Submit*

### Kesesuaian & Struktur
- [ ] Sesuai *aims & scope*, template resmi (`.docx` / LaTeX), batas kata/halaman, dan gaya selingkung
- [ ] Judul–abstrak–tujuan–kesimpulan saling konsisten; angka di abstrak = hasil = tabel
- [ ] *Research gap* dan *novelty* tertulis eksplisit di Pendahuluan
- [ ] Abstrak ID & EN setara isi dan angka; kata kunci ID & EN (indikasi umum 3–6 frasa)

### Metode, Rumus, Tabel, Gambar & Tata Letak
- [ ] Metode cukup rinci untuk direplikasi (sumber data, jumlah sampel, parameter, metrik, uji statistik)
- [ ] Rumus bernomor `(1)`, diberi tanda baca kalimat (`,` / `.`), simbol didefinisikan (`where` / `dengan ... menyatakan`), dan tidak yatim
- [ ] Judul tabel **di atas tabel** (*booktabs*, *footnote* jika ada), judul gambar **di bawah gambar** (*self-contained*, ≥ 300 dpi)
- [ ] Lolos audit `scripts/check_layout_elements.py` (penomoran urut, semua dirujuk, tanpa *"di bawah ini"* / *"below"*, hierarki heading rapi)

### Referensi & Integritas
- [ ] Seluruh sitasi ↔ daftar pustaka cocok dua arah (`check_reference_consistency.py`)
- [ ] Seluruh DOI tervalidasi atau sudah ditandai bila tidak ada akses internet (`check_doi.py`)
- [ ] Tidak ada referensi fiktif, placeholder `[PERLU SITASI]`, atau `[ISI: ...]`
- [ ] Cek *similarity* (Turnitin/iThenticate; indikasi umum ≤ 20–25%, ikuti kebijakan jurnal)

### Deklarasi & Anonimitas
- [ ] Pernyataan etika penelitian / *informed consent* (bila melibatkan manusia/hewan/data sensitif)
- [ ] Pernyataan pendanaan, konflik kepentingan, kontribusi penulis (CRediT), dan ketersediaan data/kode
- [ ] Pernyataan penggunaan AI sesuai kebijakan jurnal (AI tidak dicantumkan sebagai penulis)
- [ ] Jika ***double-blind review***: hapus nama penulis, afiliasi, email, ORCID, ucapan terima kasih yang mengidentifikasi, tautan repositori bernamapribadi, dan metadata file (`Author` di properti `.docx`/PDF)

### Gaya Bahasa & Kealamian (Anti-AI)
- [ ] EYD V / KBBI (ID) atau tata bahasa & konsistensi US/UK (EN) sudah dicek
- [ ] Lolos audit `scripts/style_naturalness_check.py` (tidak ada klise AI, variasi panjang kalimat alami, em-dash minim, transisi tidak menumpuk)
- [ ] Istilah teknis dan desimal (koma ID vs titik EN) konsisten di seluruh naskah
