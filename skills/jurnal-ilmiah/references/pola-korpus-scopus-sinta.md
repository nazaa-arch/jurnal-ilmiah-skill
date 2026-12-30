# Pola Penulisan Empiris Korpus Scopus Q1–Q3 & SINTA 1–2

Rujukan ini merangkum hasil analisis stilometri kuantitatif atas korpus nyata **13.520 artikel ilmiah unik** (metadata & abstrak dari OpenAlex) serta **879 artikel *full-text* IMRaD & struktur/layout** (617 JATS XML dari NCBI PMC untuk Scopus Q1–Q3 dan 262 PDF OJS untuk SINTA 1–2), dengan total volume **7.393.426 kata** (2.893.302 kata abstrak + 4.500.124 kata isi naskah).

Untuk standar empiris **rumus, tabel, gambar, dan tata letak dokumen**, lihat `references/rumus-tabel-gambar-layout.md`. **Gaya selingkung dan template jurnal tujuan tetap lebih utama.**

## 1. Komposisi Korpus (Edisi `v2.2.0`)

| Peringkat Jurnal | Artikel Abstrak Unik | Artikel *Full-Text* IMRaD & Layout | Sumber *Full-Text* |
| --- | ---: | ---: | --- |
| Scopus Q1 | 2.880 | 260 | NCBI PMC JATS XML (EN) |
| Scopus Q2 | 2.880 | 260 | NCBI PMC JATS XML (EN) |
| Scopus Q3 | 2.640 | 97 | NCBI PMC JATS XML (EN) |
| SINTA 1 | 2.350 (2.173 EN, 177 ID) | 107 (101 EN, 6 ID) | OJS PDF Indonesia |
| SINTA 2 | 2.770 (1.440 EN, 1.330 ID) | 155 (155 ID) | OJS PDF Indonesia |
| **Total** | **13.520** (93 jurnal unik) | **879** | **7.393.426 kata total** |

*Catatan cakupan:* 1.507 abstrak dan 161 *full-text* berbahasa Indonesia; 12.013 abstrak dan 718 *full-text* berbahasa Inggris. Karena korpus *full-text* Scopus bersumber dari jurnal *open-access* PMC (sains, komputasi, kesehatan, rekayasa), jadikan seluruh angka sebagai **indikasi empiris umum** lintas bidang.

## 2. Ritme Kalimat & *Burstiness* (*Full-Text Body* Tersaring 5–65 Kata)

| Tier & Bahasa | Docs | Kata Isi | Mean | Median | IQR | CV (*Burstiness*) | ≤12 (%) | 13–25 (%) | >25 (%) |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| `scopus_q1__en` | 260 | 1.885.620 | 23,93 | 22 | 16–30 | **0,464** | 13,4% | 48,6% | 37,9% |
| `scopus_q2__en` | 260 | 1.240.981 | 24,36 | 23 | 17–30 | **0,443** | 11,5% | 48,7% | 39,7% |
| `scopus_q3__en` | 97 | 348.154 | 23,47 | 22 | 16–29 | **0,446** | 13,1% | 50,2% | 36,7% |
| `sinta_1__en` | 101 | 494.392 | 22,18 | 20 | 15–27 | **0,477** | 16,8% | 52,4% | 30,8% |
| `sinta_2__id` | 155 | 530.977 | 20,24 | 18 | 12–25 | **0,537** | 25,3% | 50,1% | 24,6% |

**Abstrak (13.520 artikel):** Scopus Q1–Q3 EN mean **23,0–24,2 kata** (median 22–23, CV **0,377–0,385**); SINTA 1–2 EN mean **22,3–22,6 kata** (CV **0,395–0,402**); SINTA 1–2 ID mean **21,2 kata** (median 19, CV **0,453–0,504**).

## 3. Suara (*Voice*), Tanda Baca & Transisi (per 1.000 Kata *Full-Text Body*)

| Metrik (per 1.000 kata) | Scopus Q1 EN | Scopus Q2 EN | Scopus Q3 EN | SINTA 1 EN | SINTA 2 ID |
| --- | ---: | ---: | ---: | ---: | ---: |
| `we/our/us` (EN) atau `kami/peneliti` (ID) | **5,13** | **5,48** | 2,93 | 0,95 | 0,65 |
| Pasif (`was/were + V-ed` / verba `di-`) | 11,08 | 9,44 | 12,27 | 7,86 | **21,51** |
| Em-dash (`—`) | 0,50 | 0,57 | 0,46 | 0,32 | **0,07** |
| Ekor partisipial (`", thereby …ing"`) | 0,61 | 0,69 | 0,72 | 0,44 | **0,01** |

**Kepadatan pembuka kalimat transisi (per 1.000 kata *full-text*):**
- **EN (Scopus Q1, 1,89 juta kata):** `However` (0,59) paling sering, diikuti `Furthermore` (0,25), `Additionally` (0,25), `Therefore` (0,22), `Moreover` (0,19), `In contrast` (0,19), `Thus` (0,13).
- **ID (SINTA 2, 531 ribu kata):** `Berdasarkan` (0,54) dominan, lalu `Selain itu` (0,34), `Selanjutnya` (0,25), `Namun` (0,23), `Oleh karena itu` (0,16), `Dengan demikian` (0,08).

## 4. Bukti Empiris Kelangkaan Kata Klise AI (4,50 Juta Kata *Full-Text Body*)

- **Bahasa Inggris (Scopus Q1, 1.885.620 kata):**
  - **0,000/1k:** `tapestry`, `testament`, `realm`, `embark`, `in today's`
  - **0,0005–0,0095/1k:** `meticulous` (0,0005), `groundbreaking` (0,0005), `harness` (0,0021), `delve` (0,0032), `paramount` (0,0037), `seamlessly` (0,0064), `it is worth noting` (0,0074), `transformative` (0,0080), `plays a crucial role` (0,0085), `multifaceted` (0,0095)
  - **0,017–0,047/1k:** `intricate` (0,017), `foster` (0,018), `pivotal` (0,024), `underscore` (0,036), `landscape` (0,047)
- **Bahasa Indonesia (SINTA 2, 530.977 kata):**
  - **0,000/1k:** `menyelami`, `menggarisbawahi`, `tidak dapat dipungkiri`, `peran yang sangat vital`, `bukti nyata`, `sangat signifikan sekali`
  - **0,0019–0,0094/1k:** `di era digital` (0,0019), `wawasan yang berharga` (0,0019), `seiring dengan perkembangan` (0,0038), `lanskap` (0,0075), `krusial` (0,0094)
  - **Hemat dipakai:** `pada dasarnya` (0,049), `secara keseluruhan` (0,100)

## 5. Ringkasan Elemen Struktur (Rumus, Tabel, Gambar & Layout)

Statistik lengkap dan panduan praktis tersedia di `references/rumus-tabel-gambar-layout.md`:
- **Layout PDF SINTA (262 PDF):** 79,0% A4; SINTA 2 mayoritas 2 kolom (70,3%, median 8 hlm, font 10 pt, R&D digabung 71,6%), SINTA 1 mayoritas 1 kolom (66,3%, median 14 hlm, font 11 pt, R&D digabung 20,8%).
- **Tabel (3.308 tabel):** median 3/artikel di semua tier (4–5 kolom × 7–10 baris), caption Q1 median 10 kata vs SINTA 2 5 kata, *footnote* Q1 **33,8%** vs SINTA 2 **4,9%**.
- **Gambar (4.858 gambar):** median 5–6/artikel di Q1/Q2/SINTA 2, caption **Q1 median 40 kata (IQR 11–113)** vs **SINTA 2 median 4 kata**, rujukan posisional (`below`/`di bawah ini`) hanya **0,0–1,4%**.
- **Rumus:** `Eq. (N)` dominan di Q1/Q3, `Equation (N)` di Q2/SINTA 1, `Persamaan (N)` di SINTA 2 ID; 3,2–4,3 definisi `where` per artikel ber-rumus di Scopus Q1–Q3.

## 6. Kebiasaan Lama / Pola AI → Pola Alami Scopus & SINTA

| Kebiasaan lama / ciri AI | Pola alami korpus Scopus Q1–Q3 & SINTA 1–2 |
| --- | --- |
| Pembuka lebar (*"Seiring dengan perkembangan…"*, *"In today's evolving landscape…"*) | Masuk langsung ke masalah domain, angka konteks, atau celah studi pada kalimat pertama. |
| Semua kalimat seragam 18–22 kata | Variasikan ritme (CV 0,40–0,55): campur kalimat pendek tegas (8–12 kata) dengan analitis (20–32 kata). |
| Ekor partisipial otomatis (*", thereby highlighting…"*) | Akhiri pada angka/fakta, atau mulai kalimat baru yang menjelaskan implikasi konkret. |
| Em-dash (`—`) di hampir setiap paragraf | Ganti dengan koma, tanda kurung, titik koma, atau pisahkan kalimat (SINTA 2: 0,07/1k; Q1: 0,50/1k). |
| Rantai transisi (`Furthermore… Moreover… Additionally…` / `Selain itu… Lebih lanjut…`) | Jangkar kalimat baru ke subjek konkret kalimat sebelumnya. |
| Memecah argumen menjadi *bullet list* 3 poin | Tulis paragraf prosa utuh 3–5 kalimat. |
| Rujukan posisional (*"Tabel 1 di bawah ini"*, *"Fig. 1 above"*) | Sebut nomor langsung (*"Tabel 1 menyajikan…"*, *"Fig. 1 shows…"*). |
| Caption gambar terlalu pendek di target Q1–Q2 atau tabel yatim | Tulis caption mandiri di bawah gambar, di atas tabel, dan pastikan setiap elemen dirujuk di teks. |
