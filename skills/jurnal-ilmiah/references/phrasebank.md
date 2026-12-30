# Phrasebank Alami Berbasis Korpus (Scopus Q1–Q3 & SINTA 1–2)

Pola frasa di bawah ini disarikan dari **2.820 abstrak dan 350 artikel *full-text* IMRaD** (bukan kalimat klise buku teks atau pembuka khas LLM). **Selalu variasikan pembuka kalimat**, ganti slot `[…]` dengan objek/angka konkret, dan **jangan menyalin klaim tanpa bukti atau sitasi**.

## 1. Pembuka Masalah & Konteks (Langsung ke Domain)

| Fungsi | Bahasa Indonesia (SINTA 1–2) | English (Scopus Q1–Q3 / SINTA 1) |
| --- | --- | --- |
| Fakta domain langsung | *"[Masalah X] membatasi [kinerja Y] pada [konteks Z]."* | *"[Problem X] remains a practical constraint on [task Y] in [setting Z]."* |
| Skala/dampak terukur | *"Pada periode [tahun], [fenomena X] tercatat sebesar [angka] [sitasi]."* | *"Between [year] and [year], [phenomenon X] rose by [value] [ref]."* |
| Kendala praktis | *"Meskipun [metode A] akurat, kebutuhan komputasinya membatasi penerapan pada [perangkat B]."* | *"Although [method A] attains high accuracy, its memory footprint limits deployment on [setting B]."* |

*Hindari:* `"Seiring dengan perkembangan teknologi yang pesat…"` / `"In today's rapidly evolving landscape…"` / `"…has attracted considerable attention"` tanpa konteks angka.

## 2. Tinjauan Pustaka & *Research Gap*

| Fungsi | Bahasa Indonesia | English |
| --- | --- | --- |
| Sintesis netral | *"Studi terdahulu menguji [pendekatan A] untuk [kasus B] [x], [y]."* | *"Prior studies evaluated [approach A] for [task B] [x], [y]."* |
| Celah spesifik | *"Evaluasi tersebut belum mencakup kondisi [variabel X] pada [domain Y]."* | *"Few of these evaluations test [condition X] under [constraint Y]."* |
| Hasil kontradiktif | *"Temuan terkait efek [X] terhadap [Y] masih berbeda antarstudi [x], [y]."* | *"Reported effects of [X] on [Y] vary across cohorts [x], [y]."* |
| Jangkar subjek (anti-`Selain itu`) | *"Keterbatasan sampel itu membuat generalisasi ke [populasi Z] sulit dinilai."* | *"That sampling bias leaves generalization to [setting Z] untested."* |

## 3. Tujuan & Kontribusi (*Novelty*)

| Fungsi | Bahasa Indonesia | English |
| --- | --- | --- |
| Tujuan (paling lazim di korpus) | *"Penelitian ini bertujuan mengevaluasi [X] pada [data Y]."* | *"This study aims to evaluate [X] on [data Y]."* / *"This study examines [X]…"* |
| Posisi aktif (Scopus Q1–Q2) | — (jarang di SINTA; gunakan bentuk pasif/impersonal) | *"We propose [method X] to reduce [error/cost Y] without sacrificing [Z]."* |
| Pembeda langsung | *"Berbeda dengan [x], rancangan ini memasukkan [komponen Y]."* | *"Unlike [x], our design incorporates [component Y] during [stage Z]."* |

*Hindari:* `"The main contributions of this work are threefold"` jika kontribusi hanya dua atau bisa ditulis dalam satu kalimat ringkas.

## 4. Metode Penelitian

| Fungsi | Bahasa Indonesia | English |
| --- | --- | --- |
| Data & periode | *"Data diperoleh dari [sumber] sebanyak [N] sampel ([rentang waktu])."* | *"Data were collected from [source] over [period] (n = [N])."* |
| Tahap lanjutan | *"Pada tahap berikutnya, [data] dinormalisasi dengan [metode]."* | *"Each sample was normalized using [method] prior to [step]."* |
| Protokol validasi | *"Evaluasi menggunakan validasi silang [k] lipatan dengan metrik [A, B, C]."* | *"Model performance was evaluated with [k]-fold cross-validation using [A, B, C]."* |
| Pembanding | *"Kinerja dibandingkan terhadap [baseline A dan B] pada kondisi latih yang sama."* | *"We compared the model against [baselines A and B] under identical splits."* |
| Persetujuan etik | *"Prosedur ini telah memperoleh persetujuan etik dari [komite, nomor]."* | *"Ethical approval was granted by [board, ID]."* |

## 5. Hasil Penelitian (Objektif, Tanpa Hiperbola)

| Fungsi | Bahasa Indonesia | English |
| --- | --- | --- |
| Rujukan tabel/gambar | *"Tabel 1 merangkum perbandingan metrik antarskenario."* | *"As shown in Table 1, [variant A] reached [value]."* / *"Table 1 summarizes…"* |
| Angka utama | *"Hasil pengujian menunjukkan [model] mencapai [metrik] sebesar [angka]."* | *"The model achieved an [metric] of [value], compared with [value2] for [baseline]."* |
| Kontras (empiris Q1) | *"Sebaliknya, [skenario B] mengalami penurunan [metrik] sebesar [Δ]."* | *"In contrast, [condition B] reduced [metric] by [Δ] (p = [val])."* |
| Pola anomali | *"Nilai terendah terjadi pada [subset X], dengan selisih [Δ] dari rata-rata."* | *"Error rates peaked on [subset X], exceeding the mean by [Δ]."* |

## 6. Pembahasan, Keterbatasan & Saran

| Fungsi | Bahasa Indonesia | English |
| --- | --- | --- |
| Sejalan dengan studi lain | *"Temuan ini konsisten dengan laporan [x] pada [konteks Y]."* | *"These results align with [x], who observed [pattern] in [setting Y]."* |
| Berbeda dengan studi lain | *"Berbeda dengan [x], penelitian ini tidak menemukan peningkatan berarti pada [Y]."* | *"Contrary to [x], we observed no gain on [metric Y]."* |
| Penjelasan tentatif | *"Perbedaan ini kemungkinan berkaitan dengan [faktor teknis X]."* | *"This difference may reflect [technical factor X] rather than [Y]."* |
| *Hedging* terukur | *"Hasil tersebut mengindikasikan bahwa [X] cenderung efektif ketika [kondisi Y]."* | *"This suggests that [X] may improve [Y] when [condition Z] holds."* |
| Keterbatasan jujur | *"Keterbatasan utama penelitian ini adalah [cakupan data/metode X]."* | *"Two limitations constrain interpretation: [A] and [B]."* |
| Arah lanjut konkret | *"Pengujian lanjutan perlu memperluas evaluasi ke [domain/dataset X]."* | *"Future research should evaluate [method] on [external cohort/dataset]."* |

## 7. Kesimpulan (Ringkas & Berpijak pada Bukti)

| Fungsi | Bahasa Indonesia | English |
| --- | --- | --- |
| Jawaban tujuan langsung | *"Rancangan [X] berhasil menurunkan [Y] menjadi [Z] sambil menjaga [metrik W]."* | *"In this study, [method X] lowered [Y] relative to [baseline] while preserving [W]."* |
| Catatan prasyarat | *"Penerapan operasional tetap memerlukan [validasi/uji lanjutan X]."* | *"Prospective validation on [setting X] is required before operational use."* |

*Hindari:* membuka kesimpulan dengan `"Berdasarkan hasil dan pembahasan yang telah diuraikan di atas, dapat disimpulkan bahwa…"` (bertele-tele) atau menutup dengan kalimat promosi generik.
