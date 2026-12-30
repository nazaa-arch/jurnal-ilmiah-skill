# Pola Penulisan Empiris Korpus Scopus Q1–Q3 & SINTA 1–2

Rujukan ini merangkum hasil analisis stilometri kuantitatif atas korpus nyata **2.820 artikel ilmiah** (metadata & abstrak dari OpenAlex) serta **350 artikel *full-text* IMRaD** (JATS XML dari NCBI PMC untuk Scopus Q1–Q3 dan PDF OJS untuk SINTA 1–2), dengan total volume **2.357.078 kata** (600.843 kata abstrak + 1.756.235 kata isi naskah).

Gunakan temuan ini untuk mengalibrasi ritme kalimat, suara (*voice*), transisi, dan tanda baca agar naskah terdengar alami seperti artikel terbitan reviewer-teruji—bukan keluaran template AI. **Gaya selingkung dan template jurnal tujuan tetap lebih utama.**

## 1. Komposisi Korpus

| Peringkat Jurnal | Artikel Abstrak Unik | Artikel *Full-Text* IMRaD | Sumber *Full-Text* |
| --- | ---: | ---: | --- |
| Scopus Q1 | 580 | 95 | NCBI PMC JATS XML (EN) |
| Scopus Q2 | 580 | 85 | NCBI PMC JATS XML (EN) |
| Scopus Q3 | 540 | 40 | NCBI PMC JATS XML (EN) |
| SINTA 1 | 500 (473 EN, 27 ID) | 55 (54 EN, 1 ID) | OJS PDF Indonesia |
| SINTA 2 | 620 (240 EN, 380 ID) | 75 (75 ID) | OJS PDF Indonesia |
| **Total** | **2.820** (69 jurnal unik) | **350** | **2.357.078 kata total** |

*Catatan cakupan:* 407 abstrak dan 76 *full-text* berbahasa Indonesia; 2.413 abstrak dan 274 *full-text* berbahasa Inggris. Karena korpus *full-text* Scopus didominasi jurnal *open-access* berbasis PMC (sains, komputasi, kesehatan, rekayasa), jadikan angka di bawah ini sebagai **indikasi empiris umum** lintas bidang, bukan batas kaku.

## 2. Ritme Kalimat & *Burstiness* (Tersaring 5–65 Kata, Tanpa Header PDF/Tabel)

| Tier & Bahasa | Kalimat ($n$) | Mean | Median | IQR (Q25–Q75) | P10–P90 | SD | CV (*Burstiness*) | Pendek ≤12 | Sedang 13–25 | Panjang >25 |
| --- | ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: |
| `scopus_q1__en` | 21.243 | 24,72 | 23 | 17–31 | 12–40 | 11,19 | **0,453** | 11,5% | 47,6% | 40,8% |
| `scopus_q2__en` | 16.785 | 24,14 | 23 | 17–30 | 12–38 | 10,34 | **0,428** | 10,4% | 51,1% | 38,6% |
| `scopus_q3__en` | 5.513 | 23,34 | 22 | 16–29 | 11–37 | 10,51 | **0,450** | 13,9% | 49,8% | 36,3% |
| `sinta_1__en` | 11.191 | 22,19 | 20 | 14–28 | 10–37 | 10,85 | **0,489** | 17,7% | 51,3% | 31,0% |
| `sinta_1__id` | 197 | 20,02 | 18 | 14–23 | 11–31 | 9,63 | **0,481** | 19,8% | 59,9% | 20,3% |
| `sinta_2__id` | 10.156 | 19,96 | 18 | 12–25 | 9–35 | 10,89 | **0,545** | 26,7% | 49,3% | 24,0% |

**Pola kunci:** penulis manusia tidak menulis setiap kalimat pada panjang seragam (mis. selalu 18–20 kata). Nilai **CV ≥ 0,40** menunjukkan variasi alami antara kalimat pendek yang tegas (temuan/klaim/batasan) dan kalimat sedang–panjang yang mengaitkan metode, parameter, serta pembandingan literatur.

## 3. Profil Bagian IMRaD (*Full-Text*)

- **Panjang paragraf (*mean sentences/paragraph*):** EN `abstract` 7,0 | `introduction` 4,69 | `methods` 3,81 | `results` 4,08 | `discussion` 4,98 | `conclusion` 4,54. ID `abstract` 5,39 | `introduction` 3,84 | `methods` 3,28 | `results_discussion` 2,65 | `conclusion` 3,57.
- **Panjang kalimat abstrak (metadata 2.820 artikel):** Scopus Q1–Q3 EN mean 22,9–24,2 kata (IQR 16–29, CV 0,42–0,46). SINTA 1 EN mean 22,5 kata (CV 0,43). SINTA 2 ID mean 21,3 kata (IQR 14–26, CV 0,48).
- **Daftar berpoin (*bullet list*) di isi prosa:** sangat rendah di Scopus Q1–Q3 (0,0–1,96% baris), masih rendah di SINTA 2 ID (1,45% di Hasil & Pembahasan; 6,6–6,8% di Metode/Pendahuluan untuk daftar kriteria/spesifikasi). **Utamakan paragraf naratif**, bukan pecahan *bullet points* di Pendahuluan atau Pembahasan.

## 4. Suara (*Voice*), Tanda Baca & Transisi (per 1.000 Kata *Full-Text Body*)

| Metrik (per 1.000 kata) | Scopus Q1 EN | Scopus Q2 EN | Scopus Q3 EN | SINTA 1 EN | SINTA 2 ID |
| --- | ---: | ---: | ---: | ---: | ---: |
| `we/our/us` (EN) atau `kami/peneliti` (ID) | **5,05** | **4,24** | 2,75 | 0,56 | 0,75 |
| `this study/paper` (EN) atau `penelitian ini` (ID) | 1,09 | 1,34 | 0,92 | **2,01** | **2,04** |
| Pasif (`was/were + V-ed` / verba `di-`) | 10,75 | 9,52 | 12,41 | 7,91 | **22,79** |
| Em-dash (`—`) | 0,55 | 0,70 | 0,42 | 0,12 | **0,02** |
| Titik koma (`;`) | 2,99 | 3,58 | 4,11 | 4,46 | 1,37 |
| Ekor partisipial (`", thereby …ing"`) | 0,71 | 0,98 | 0,71 | 0,29 | **0,01** |

**Perbedaan suara paling mencolok:** Scopus Q1–Q2 lazim memakai *"We evaluate…"* / *"Our results show…"* (9× lebih sering daripada SINTA 1 EN), sedangkan SINTA 1–2 lebih memilih konstruksi impersonal (`penelitian ini` / `this study` dan verba pasif `di-`). Sesuaikan *voice* dengan tier jurnal target.

**Kepadatan pembuka kalimat transisi (per 1.000 kata *full-text*):**
- **EN (Scopus Q1):** `However` (0,68) paling sering, diikuti `Additionally` (0,32), `Furthermore` (0,28), `Therefore` (0,26), `In contrast` (0,26), `Moreover` (0,20). Pada draf AI, `Furthermore`/`Moreover`/`Additionally` sering muncul 3–6× lebih padat.
- **ID (SINTA 2):** `Berdasarkan` (0,72) dominan, lalu `Selain itu` (0,36), `Selanjutnya` (0,31), `Namun` (0,26), `Oleh karena itu` (0,21), `Dengan demikian` (0,08). Hindari membuka tiga paragraf berturut-turut dengan `Selain itu` atau `Oleh karena itu`.

## 5. Bukti Empiris Kelangkaan Kata Klise AI (per 1.000 Kata *Full-Text Body*)

Kata-kata favorit LLM hampir tidak muncul di artikel terbitan nyata:

- **Bahasa Inggris (Scopus Q1, 624.931 kata):**
  - **0,000/1k:** `delve`, `tapestry`, `testament`, `realm`, `embark`, `in today's`
  - **0,001–0,009/1k:** `harness` (0,002), `meticulous` (0,002), `groundbreaking` (0,002), `seamlessly` (0,003), `paramount` (0,003), `it is worth noting` (0,005), `transformative` (0,006), `multifaceted` (0,008)
  - **0,01–0,05/1k:** `plays a crucial role` (0,011), `foster` (0,019), `intricate` (0,026), `landscape` (0,027), `pivotal` (0,032), `underscore` (0,048)
- **Bahasa Indonesia (SINTA 2, 250.532 kata):**
  - **0,000/1k:** `menyelami`, `menggarisbawahi`, `tidak dapat dipungkiri`, `seiring dengan perkembangan`, `peran yang sangat vital`, `bukti nyata`, `wawasan yang berharga`, `sangat signifikan sekali`
  - **0,004–0,016/1k:** `krusial` (0,004), `di era digital` (0,004), `lanskap` (0,016)
  - **Sedikit dipakai (jaga hemat):** `pada dasarnya` (0,044), `secara keseluruhan` (0,116)

## 6. Kebiasaan Lama / Pola AI → Pola Alami Scopus & SINTA

| Kebiasaan lama / ciri AI | Pola alami korpus Scopus Q1–Q3 & SINTA 1–2 |
| --- | --- |
| Pembuka lebar: *"Seiring dengan perkembangan teknologi…"* / *"In today's rapidly evolving landscape…"* | Masuk langsung ke masalah domain, angka konteks, atau keterbatasan metode terdahulu pada kalimat pertama. |
| Semua kalimat seragam 18–22 kata | Variasikan ritme (CV 0,40–0,60): sisipkan kalimat pendek 8–12 kata untuk klaim/hasil tegas di antara kalimat analitis 20–32 kata. |
| Ekor partisipial otomatis: *", thereby highlighting the importance of…"* | Hentikan kalimat pada fakta/angka, atau mulai kalimat baru yang menjelaskan implikasi konkret. |
| Em-dash (`—`) di hampir setiap paragraf | Ganti dengan koma, tanda kurung, titik koma, atau dua kalimat terpisah. Target ≤ 0,8/1k kata (ID) atau ≤ 1,2/1k kata (EN). |
| Rantai transisi mekanis (`Furthermore, … Moreover, … Additionally, …` / `Selain itu, … Lebih lanjut, …`) | Jangkar kalimat baru ke subjek konkret kalimat sebelumnya (*"Penurunan recall ini…"* / *"This drop in recall…"*). |
| Memecah argumen menjadi *bullet list* 3 poin dengan label tebal | Tulis paragraf prosa utuh 3–5 kalimat; simpan *bullet* hanya untuk spesifikasi teknis atau item kuesioner bila perlu. |
| Pujian hiperbolis (*groundbreaking, transformative, krusial, sangat vital*) | Laporkan besar efek, perbandingan *baseline*, dan *hedging* terkalibrasi (*suggests, indicates, berpotensi, mengindikasikan*). |
| Frasa buku teks kaku (*"The main contributions are threefold"*, *"Berdasarkan hasil dan pembahasan, dapat disimpulkan bahwa…"*) | Langsung nyatakan kontribusi atau jawaban tujuan: *"We make two contributions: …"* / *"Arsitektur yang dirancang menurunkan latensi…"*. |
