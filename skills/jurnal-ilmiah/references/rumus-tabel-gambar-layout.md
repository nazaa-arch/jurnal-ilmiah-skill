# Panduan Rumus, Tabel, Gambar, dan Tata Letak (Korpus 13.520 Artikel)

Seluruh patokan empiris di bawah ini disarikan dari **879 artikel *full-text* IMRaD** (617 JATS XML Scopus Q1–Q3 dari NCBI PMC dan 262 PDF OJS SINTA 1–2) yang memuat **3.308 tabel**, **4.858 gambar**, dan **3.800+ persamaan bernomor**, sebagai bagian dari korpus **13.520 artikel unik** (7.393.426 kata). **Template dan gaya selingkung jurnal tujuan selalu lebih utama.**

## 1. Tata Letak Dokumen & Arsitektur Setiap Bagian

| Parameter Tata Letak | Scopus Q1–Q3 (XML) | SINTA 1 (EN, 101 PDF) | SINTA 2 (ID, 155 PDF) |
| --- | --- | --- | --- |
| Ukuran kertas (262 PDF OJS) | Sesuai template | **A4** (mayoritas; 79,0% lintas OJS) | **A4** (mayoritas; Letter 11,8%) |
| Kolom halaman | Sesuai jurnal | **1 kolom 66,3%** · 2 kolom 29,7% | **2 kolom 70,3%** · 1 kolom 27,7% |
| Panjang artikel (median, IQR) | Bervariasi | **14 hlm** (11–17) | **8 hlm** (7–10) |
| Ukuran & jenis *font* isi | Sesuai template | **11,0 pt** (*Times New Roman* / *Book Antiqua*) | **10,0 pt** (*Times New Roman* 63% lintas OJS) |
| Jumlah bagian utama (*top sec*) | 5,8–7,0 | 5,0 | 6,6 |
| Rata-rata subbagian (*subsection*) | Q1: **16,8** · Q2: **13,4** · Q3: **9,2** | **6,7** | **4,4** |
| **Hasil & Pembahasan digabung** | **6,2–9,2%** (>90% dipisah) | **20,8%** | **71,6%** (dominan digabung) |
| Proporsi kata isi IMRaD (rata-rata) | Pend. 21,7% · Met. 34,0% · Has. 34,0% · Pemb. 23,7% · Kes. 6,4% | (sebagian digabung: R&D 32,3%) | Pend. 28,9% · Met. 32,8% · R&D 32,3% · Kes. 7,9% |

**Aturan tata letak praktis:**
- **Jangan lompat level *heading*** (mis. `##` langsung ke `####`) dan **jangan campur penomoran** (`I.` Romawi dengan `1.` Arab dalam satu naskah).
- **Scopus Q1–Q3** biasanya memisahkan `Results` dan `Discussion` serta memakai banyak subbagian terstruktur (`2.1`, `2.2`, `3.1`) agar reviewer mudah melompat ke detail metode dan temuan.
- **SINTA 2 (ID)** lazim memakai format A4 2 kolom, font 10 pt, panjang 7–10 halaman, dan menggabungkan `Hasil dan Pembahasan`.
- **Hindari blok teks padat > 7 kalimat** maupun pecahan *bullet* berlabel tebal di Pendahuluan/Pembahasan; gunakan paragraf naratif 3–5 kalimat.

## 2. Penulisan Rumus & Notasi Matematis

Temuan korpus (879 *full-text*): persamaan bernomor muncul pada **41,5% artikel Q1** (median 7,5; IQR 3–14), **50,4% artikel Q2** (median 9,0; IQR 4–17,5), **22,7% artikel Q3** (median 6,0), **6,9% SINTA 1**, dan **10,3% SINTA 2**.

- **Pilih *display equation* vs *inline math*:**
  - *Display equation* (baris terpisah, nomor rata kanan `(1)`, `(2)`): untuk definisi fungsi objektif, model utama, uji statistik inti, atau persamaan yang akan dirujuk ulang di teks.
  - *Inline math* (`$n = 1{,}200$`, `$p < 0{,}05$`, `$\alpha = 0{,}01$`): untuk variabel tunggal, batas nilai, dan metrik pendek.
- **Perlakukan rumus sebagai bagian dari kalimat:** beri tanda koma (`,`) bila kalimat berlanjut ke definisi simbol (*where…* / *dengan…*) atau titik (`.`) bila kalimat berakhir di rumus. (Di korpus Q2, proporsi koma/titik eksplisit sangat kuat: 440 koma & 633 titik di dalam XML teranotasi.)
- **Definisikan setiap simbol tepat setelah kemunculan pertama** (korpus Q1–Q3 rata-rata memuat **3,2–4,3** blok definisi `where` per artikel ber-rumus):
  - **EN:** tanpa huruf kapital/indent di awal baris: `where $\mathcal{L}$ denotes the cross-entropy loss and $N$ is the batch size.`
  - **ID:** gunakan `dengan ... menyatakan ...` atau blok `keterangan:` — **hindari** `di mana` sebagai kata sambung definisi (EYD V).
- **Konsistensi rujukan persamaan** (jangan dicampur dalam satu naskah):
  - **Scopus Q1 / Q3:** `Eq. (1)` dominan (Q1: 105 vs 56 `Equation (1)`; Q3: 74 vs 27).
  - **Scopus Q2 / SINTA 1 (EN):** `Equation (1)` lazim (Q2: 236 vs 66 `Eq. (1)`).
  - **SINTA 2 (ID):** `Persamaan (1)` dominan (58 vs 26 `Persamaan 1`).
- **Tipografi matematis:** variabel skalar dicetak *miring* ($x, y, \alpha$), vektor/matriks dicetak **tebal** ($\mathbf{W}, \mathbf{x}$) atau sesuai template jurnal, nama fungsi standar dan satuan dicetak **tegak** ($\sin, \log, \arg\max, \text{ms}, \text{kg}$).
- **Dilarang persamaan yatim (*orphan equation*):** setiap persamaan bernomor wajib dirujuk minimal satu kali di dalam teks.

## 3. Penulisan & Tata Letak Tabel

Temuan korpus (**3.308 tabel**): median **3 tabel per artikel** konsisten di seluruh peringkat (IQR 1–5 di Q1–Q3 & SINTA 1; 1–7 di SINTA 2), ukuran median **4–5 kolom × 7–10 baris**, dan rujukan posisional (`below`/`di bawah ini`) hanya **0,11%–1,40%**.

- **Posisi judul (*caption*): selalu di atas tabel** (rata kiri atau rata tengah sesuai template), satu baris ringkas tanpa titik di akhir jika berupa frasa.
  - Panjang caption empiris (median, IQR): **Scopus Q1: 10 kata** (6–13) · Q2: **9** (6–16) · Q3: **8** (6–12) · SINTA 1: **7** (4–10) · SINTA 2: **5** (3–6).
- **Format garis (*booktabs*):** gunakan **3 garis horizontal saja** (atas header, bawah header, bawah tabel) dan **tanpa garis vertikal**.
- **Catatan kaki tabel:** sangat lazim di jurnal papan atas (**Q1: 33,8%**, Q2: 27,3%, Q3: 23,8%, SINTA 1: 18,8%, vs SINTA 2 baru 4,9%). Jelaskan singkatan kolom, satuan, nilai *bold* (terbaik), dan makna tanda signifikansi (`*p < 0,05`, `**p < 0,01`) tepat di bawah garis penutup tabel.
- **Perataan & angka:** kolom teks rata kiri, kolom angka rata kanan atau sejajar koma desimal, jumlah desimal seragam per kolom (mis. `0,924`, bukan campur `0,92` dan `0,9241`).
- **Cara merujuk di prosa:** sebut nomor langsung (*"Tabel 1 merangkum…"* / *"Table 1 summarizes…"*). **Hindari** *"Tabel 1 di bawah ini"* / *"Table 1 below"*. Jangan menyalin ulang seluruh sel tabel ke dalam paragraf; sorot selisih utama, nilai tertinggi/terendah, dan pola anomali.

## 4. Penulisan & Tata Letak Gambar & Grafik

Temuan korpus (**4.858 gambar**): median **6 gambar** di Q1 (IQR 3–8), **5** di Q2 (2–8) dan SINTA 2 (1–9), **3** di Q3 (2–7). Rujukan posisional (`below`/`di atas`) hanya **0,00%–1,16%**.

- **Posisi judul (*caption*): selalu di bawah gambar.**
- **Kemandirian caption (perbedaan paling tajam antarperingkat!):**
  - **Scopus Q1:** median **40 kata** (IQR **11–113**) — caption bersifat *self-contained* (menjelaskan panel, kondisi eksperimen, makna sumbu/warna, *error bar*, dan sampel $n$).
  - **Scopus Q2–Q3:** median **17–22 kata** (IQR 7–55).
  - **SINTA 1–2:** median **4–6 kata** (IQR 3–9) — ringkas, namun bila ingin naik kelas ke Scopus Q1–Q2, perjelas ringkasan temuan utama di dalam caption.
- **Multi-panel `(a), (b), (c)`:** lazim pada Q2 (**12,2%**) dan Q3 (**11,2%**) untuk menghemat ruang halaman dibanding menumpuk banyak gambar terpisah. Label setiap panel konsisten di pojok kiri atas dan definisikan masing-masing di caption.
- **Konsistensi label rujukan:** pilih **satu** gaya di seluruh naskah: `Fig. 1` (dipakai **93,3%** di korpus Q1: 5.516 vs 393), `Figure 1` (dominan di Q2: 1.772 vs 463), atau `Gambar 1` (dominan di SINTA 2 ID: 1.466). Jangan campur `Fig. 1` dan `Figure 1` dalam satu artikel.
- **Kualitas teknis:** grafik/diagram dalam format vektor (PDF/SVG/EPS) atau PNG/TIFF ≥ **300 dpi** (line art ≥ 600 dpi), sumbu berlabel + satuan, palet ramah buta warna (*Okabe-Ito* / *viridis*), dan tidak boleh ada gambar yatim.

## 5. Contoh Siap Pakai (ID & EN)

### Rumus dengan definisi simbol (ID — SINTA 1–2)
```markdown
Kinerja klasifikasi pada kelas tidak seimbang dievaluasi menggunakan *macro F1-score* seperti pada Persamaan (1),

$$F1_{\text{macro}} = \frac{1}{C} \sum_{c=1}^{C} \frac{2 \, P_c \, R_c}{P_c + R_c}, \tag{1}$$

dengan $C$ menyatakan jumlah kelas, $P_c$ menyatakan presisi kelas ke-$c$, dan $R_c$ menyatakan *recall* kelas ke-$c$.
```

### Tabel *booktabs* dalam LaTeX (EN — Scopus Q1–Q2)
```latex
\begin{table}[t]
\centering
\caption{Classification performance on the held-out test set ($n = 1{,}172$).}
\label{tab:main-results}
\begin{tabular}{lcccc}
\toprule
Model & Accuracy (\%) & Macro F1 (\%) & Params (M) & Latency (ms) \\
\midrule
VGG16 (baseline) & 91.8 & 91.2 & 134.3 & 48.6 \\
MobileNetV3-Small & \textbf{92.4} & \textbf{92.6} & \textbf{2.5} & \textbf{10.8} \\
\bottomrule
\end{tabular}
\vspace{2pt}
\footnotesize{Note: Bold values indicate the best result per column. Latency measured on CPU (batch size 1).}
\end{table}
```

### Caption Gambar *Self-Contained* (EN — Scopus Q1)
> **Fig. 1.** Held-out evaluation of lightweight CNN variants across five stratified folds ($n = 1{,}172$ radiographs). **(a)** Receiver operating characteristic curves showing mean area under the curve (AUC) with shaded 95% confidence intervals. **(b)** Inference latency per image versus model size on single-thread CPU; dashed line denotes the 20 ms triage budget.

*(Seluruh angka pada contoh di atas bersifat sintetis untuk demonstrasi format.)*
