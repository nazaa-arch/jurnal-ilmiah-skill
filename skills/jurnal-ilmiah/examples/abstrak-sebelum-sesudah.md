# Contoh Perbaikan Abstrak (Sebelum vs Sesudah)

Contoh berikut bersifat **ilustratif/sintetis** untuk menunjukkan peningkatan kejelasan, keringkasan, kesetaraan bilingual, ritme kalimat alami (setara korpus SINTA 1–2 & Scopus Q1–Q2), serta penghapusan klise khas AI.

## Sebelum (Klise, Kaku, Tanpa Angka Hasil)

> Seiring dengan perkembangan teknologi yang sangat pesat sekali di era digital saat ini, analisa citra medis memainkan peran yang sangat vital di mana metode deep learning sering digunakan oleh para peneliti-peneliti. Pada penelitian ini penulis akan membahas penggunaan metode CNN untuk mengklasifikasikan citra — sehingga memberikan wawasan yang berharga. Data dikumpulkan dari dataset publik dan kemudian dilakukan proses pengolahan data. Hasil yang diperoleh menunjukkan bahwa metode yang diusulkan sangat baik dan akurat serta tidak dapat dipungkiri dapat membantu tenaga medis di masa depan.

**Masalah utama:**
- Klise pembuka & frasa AI (*"Seiring dengan perkembangan teknologi…"*, *"di era digital"*, *"memainkan peran yang sangat vital"*, *"wawasan yang berharga"*, *"tidak dapat dipungkiri"*).
- Pleonasme (*"sangat pesat sekali"*, *"para peneliti-peneliti"*), kata tidak baku (*"analisa"*), kata sambung salah (*"di mana"*), dan tanda em-dash yang tidak lazim di korpus SINTA 2 (`0,02/1k kata`).
- Tidak menyebutkan jenis citra, jumlah sampel, *baseline*, metrik, maupun **angka hasil**.

## Sesudah (Ritme Alami SINTA 1–2 / Scopus Q1–Q2, Baku, Berangka)

### Abstrak
> Triase dini pneumonia dari citra rontgen dada masih terkendala keterbatasan komputasi di fasilitas kesehatan primer. Penelitian ini mengevaluasi arsitektur *convolutional neural network* (CNN) ringan berbasis MobileNetV3-Small untuk klasifikasi biner pneumonia. Sebanyak 5.856 citra publik dibagi secara terstratifikasi ke dalam data latih, validasi, dan uji. Setiap citra melalui tahapan *resizing*, normalisasi intensitas, dan augmentasi geometris sebelum pelatihan. Pada data uji, model mencapai akurasi 92,4%, sensitivitas 93,1%, dan *F1-score* 92,6%. Ukuran model tercatat 10,8 MB, jauh lebih ringkas daripada *baseline* VGG16 dengan kinerja diagnostik yang sebanding. Temuan ini mengindikasikan bahwa model ringan berpotensi mendukung skrining awal pada perangkat berdaya terbatas. Namun, validasi prospektif lintas rumah sakit tetap diperlukan sebelum penggunaan klinis.

**Kata kunci:** citra rontgen dada; klasifikasi biner; MobileNetV3; pembelajaran mesin ringan; pneumonia

### Abstract
> Early triage of pneumonia from chest radiographs remains constrained by limited computing capacity in primary care clinics. This study evaluates a lightweight convolutional neural network (CNN) based on MobileNetV3-Small for binary pneumonia classification. A public dataset of 5,856 radiographs was partitioned into stratified training, validation, and test sets, with images resized, normalized, and geometrically augmented before training. On the held-out test set, the model reached 92.4% accuracy, 93.1% sensitivity, and a 92.6% F1-score. Its 10.8 MB footprint was substantially smaller than the VGG16 baseline while retaining comparable diagnostic performance. Compact CNNs may therefore assist preliminary screening on low-power hardware. Prospective multi-center validation is still required before clinical deployment.

**Keywords:** binary classification; chest radiograph; lightweight deep learning; MobileNetV3; pneumonia

**Catatan kualitas gaya:**
- Panjang kalimat bervariasi alami (ID: 12–21 kata; EN: 11–25 kata), tanpa em-dash (`—`), tanpa ekor partisipial (`", thereby highlighting..."`), dan tanpa kata klise AI (*delve, pivotal, krusial, lanskap*).
- Angka identik dan terkonversi desimal/ribuan dengan benar (`5.856` / `5,856`; `92,4%` / `92.4%`).
- *(Seluruh angka pada contoh di atas bersifat sintetis untuk demonstrasi format.)*
