# Gaya Bahasa Indonesia Ilmiah (SINTA 1–2 & EYD V/KBBI)

Gunakan rujukan ini saat menulis, menyunting, atau memeriksa naskah Bahasa Indonesia. Pola kalimat dan ritme dikalibrasi dari korpus **1.507 abstrak dan 161 artikel *full-text* IMRaD SINTA 1–2** (530.977 kata isi; lihat `references/pola-korpus-scopus-sinta.md` dan `references/rumus-tabel-gambar-layout.md` untuk standar rumus, tabel, gambar, serta tata letak). **Gaya selingkung jurnal selalu lebih utama.**

## 1. Variasi Panjang Kalimat (*Burstiness*) & Sudut Pandang

- **Jangan mematok panjang seragam.** Korpus *full-text* SINTA 1–2 berbahasa Indonesia memiliki **mean 20,0 kata** (median **18**, IQR **12–25**, **CV 0,48–0,55**): sekitar **20–27%** kalimat pendek (≤ 12 kata), **49–60%** sedang (13–25 kata), dan **20–24%** panjang (> 25 kata).
- Padukan kalimat pendek yang lugas untuk menyatakan temuan atau batasan dengan kalimat sedang–panjang yang memuat parameter, alasan, dan sitasi. Hindari kalimat bertumpuk (> 38–40 kata tanpa jeda logis) agar mudah dipindai reviewer.
- Satu gagasan utama per kalimat; subjek dan predikat jelas.
- **Sudut pandang (*voice*) SINTA 1–2:** didominasi bentuk pasif/impersonal (`di-` **22,8/1k kata**, `penelitian ini` **2,04/1k**), sementara `kami/peneliti` sangat jarang (**0,75/1k**). Tulis *"Data dikumpulkan…"*, *"Pengujian dilakukan…"*, *"Penelitian ini mengevaluasi…"*.

## 2. Menghindari Gaya AI dalam Artikel SINTA 1–2

Hasil pemindaian 250.532 kata isi artikel SINTA 2 membuktikan bahwa penanda "gaya AI" hampir tidak pernah muncul pada naskah terbitan nyata:

- **Hindari kata/frasa klise AI (empiris 0,000–0,016/1k kata di SINTA 2):** `menyelami`, `menggarisbawahi`, `tidak dapat dipungkiri`, `seiring dengan perkembangan`, `di era digital`, `peran yang sangat vital`, `bukti nyata`, `wawasan yang berharga`, `krusial`, `lanskap`, `sangat signifikan sekali`. Gunakan diksi lugas: *penting*, *menunjukkan*, *berpengaruh*, *meningkat sebesar X%*.
- **Batasi pembuka transisi otomatis:** di korpus SINTA 2, `Berdasarkan` (0,72/1k) paling lazim, sedangkan `Selain itu` hanya 0,36/1k, `Selanjutnya` 0,31/1k, `Namun` 0,26/1k, dan `Oleh karena itu` 0,21/1k. Jangan memulai tiga paragraf berturut-turut dengan `Selain itu,` atau `Lebih lanjut,`. **Jangkar kohesi lewat subjek kalimat sebelumnya** (mis. *"Pola kesalahan tersebut terutama muncul pada kelas minoritas."*).
- **Minimalkan tanda pisah em-dash (`—`):** kepadatan di korpus SINTA 2 hanya **0,02/1k kata** (praktis nol). Ganti dengan koma, tanda kurung, titik koma, atau pecah menjadi dua kalimat.
- **Jaga prosa tetap naratif:** hindari memecah argumen Pendahuluan atau Pembahasan menjadi deretan *bullet points* berlabel tebal (`- **Aspek X:** ...`). Di korpus SINTA 2, rata-rata paragraf terdiri atas 3–4 kalimat utuh (5–6 kalimat di abstrak).
- **Hindari penutup meta & klaim kosong:** buang *"Secara keseluruhan, temuan ini memberikan wawasan yang berharga…"*. Tutup paragraf dengan implikasi konkret, perbandingan angka, atau keterbatasan nyata.

## 3. Kata Baku vs Tidak Baku (KBBI)

| Tidak baku (hindari) | Baku (gunakan) |
| --- | --- |
| analisa | **analisis** |
| metoda | **metode** |
| sistim | **sistem** |
| efektifitas | **efektivitas** |
| aktifitas | **aktivitas** |
| resiko | **risiko** |
| praktek | **praktik** |
| tehnik | **teknik** |
| kwalitas / kwantitas | **kualitas / kuantitas** |
| kwantitatif | **kuantitatif** |
| subyek / obyek | **subjek / objek** |
| hipotesa | **hipotesis** |
| prosentase | **persentase** |
| standarisasi | **standardisasi** |
| merubah | **mengubah** |
| mensintesis / mensimulasikan | **menyintesis / menyimulasikan** |
| mempopulerkan | **memopulerkan** |

Catatan: kata **data** sudah bermakna jamak sekaligus tunggal — hindari *"data-data"*.

## 4. Kesalahan Sintaksis yang Sering Muncul

- ***"Di mana"*** sebagai kata sambung (terjemahan harfiah *where*) → ganti dengan **yang**, **tempat**, atau pecah menjadi dua kalimat.
- ***"Daripada"*** untuk menyatakan asal/milik → ganti dengan **dari** atau **milik**. Gunakan *daripada* hanya untuk perbandingan.
- Pleonasme: *"adalah merupakan"*, *"bagi untuk"*, *"sangat … sekali"*, *"para peneliti-peneliti"*, *"saling bantu-membantu"* → pilih satu kata saja.
- Singkatan informal di dalam paragraf: *"dll."*, *"dsb."*, *"dkk."* (kecuali aturan sitasi), *"yg"*, *"dgn"* → tulis lengkap atau sebutkan secara spesifik.

## 5. Istilah Asing & Padanan

- Istilah asing yang belum diserap ke KBBI dicetak *miring*: *machine learning*, *dataset*, *preprocessing*, *overfitting*, *framework*, *baseline*.
- Boleh menyertakan padanan Indonesia saat kemunculan pertama, lalu konsisten di seluruh naskah: *"pembelajaran mesin (machine learning)"*.
- Jangan mencampur istilah untuk konsep yang sama dalam satu naskah (mis. kadang *akurasi*, kadang *ketepatan* untuk merujuk metrik `accuracy`).

## 6. Penulisan `di-` (Awalan) vs `di` (Kata Depan)

- **Disambung** bila membentuk kata kerja pasif: *dianalisis*, *digunakan*, *diperoleh*, *dilakukan*, *ditunjukkan*, *disimpulkan*.
- **Dipisah** bila menyatakan tempat atau waktu: *di Indonesia*, *di laboratorium*, *di bagian atas*, *di dalam tabel*, *di sini*.

## 7. Angka, Desimal, Satuan & Persen

- Bahasa Indonesia menggunakan **koma untuk desimal** (`0,95`; `92,4%`) dan **titik untuk ribuan** (`10.000`). Jangan mencampur format titik-koma dengan naskah bahasa Inggris.
- Satuan dipisah satu spasi dari angka (`5 kg`, `100 ms`, `300 dpi`).
- Tanda persen menempel langsung pada angka (`95%`, `12,3%`).
- Bilangan kurang dari 10 di awal kalimat ditulis dengan huruf: *"Tiga skenario pengujian dirancang…"*, bukan *"3 skenario…"*.
- Pastikan setiap angka di **Abstrak**, **Hasil**, **Tabel**, dan **Pembahasan** bernilai identik.

## 8. Abstrak Bilingual yang Setara

- *Abstract* (English) **bukan terjemahan kata demi kata** dari *Abstrak* (Indonesia), namun **wajib setara isi, klaim, dan angka**.
- Periksa desimal lintas bahasa: `92,4%` (ID) menjadi `92.4%` (EN), `5.856` (ID) menjadi `5,856` (EN).
