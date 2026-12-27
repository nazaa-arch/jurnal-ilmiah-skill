# Contoh Perbaikan Abstrak (Sebelum vs Sesudah)

Contoh berikut bersifat **ilustratif/sintetis** untuk menunjukkan peningkatan kejelasan, keringkasan, kesetaraan bilingual, dan penggunaan angka nyata.

## Sebelum (Terlalu Umum, Tanpa Angka Hasil)

> Seiring dengan perkembangan teknologi yang sangat pesat sekali saat ini, analisa citra medis menjadi hal yang penting di mana metode deep learning sering digunakan oleh para peneliti-peneliti. Pada penelitian ini penulis akan membahas penggunaan metode CNN untuk mengklasifikasikan citra. Data dikumpulkan dari dataset publik dan kemudian dilakukan proses pengolahan data. Hasil yang diperoleh menunjukkan bahwa metode yang diusulkan sangat baik dan akurat serta dapat membantu tenaga medis di masa depan.

**Masalah utama:**
- Klise pembuka (*"Seiring dengan perkembangan teknologi…"*), pleonasme (*"sangat pesat sekali"*, *"para peneliti-peneliti"*).
- Kata tidak baku (*"analisa"*), kata sambung salah (*"di mana"*).
- Tidak menyebutkan jenis citra, jumlah sampel, nama *baseline*/metode pembanding, metrik, maupun **angka hasil**.

## Sesudah (IMRaD Ringkas, Baku, Berangka)

### Abstrak
> Klasifikasi dini pneumonia pada citra rontgen dada penting untuk mempercepat triase di fasilitas kesehatan dengan sumber daya terbatas. Penelitian ini bertujuan mengevaluasi arsitektur *convolutional neural network* (CNN) ringan berbasis MobileNetV3-Small untuk klasifikasi biner citra rontgen dada dengan tetap menjaga kebutuhan komputasi rendah. Sebanyak 5.856 citra publik dibagi secara terstratifikasi menjadi data latih, validasi, dan uji, kemudian melalui tahapan *resizing*, normalisasi, dan augmentasi geometris. Hasil pengujian menunjukkan bahwa model yang diusulkan mencapai akurasi 92,4%, sensitivitas 93,1%, dan *F1-score* 92,6% dengan ukuran model 10,8 MB—mengungguli *baseline* VGG16 pada efisiensi parameter sambil mempertahankan kinerja sebanding. Temuan ini mengindikasikan bahwa model ringan berpotensi mendukung alat bantu skrining awal pada perangkat berdaya terbatas, meskipun validasi prospektif lintas rumah sakit tetap diperlukan sebelum penggunaan klinis.

**Kata kunci:** citra rontgen dada; klasifikasi biner; MobileNetV3; pembelajaran mesin ringan; pneumonia

### Abstract
> Early classification of pneumonia on chest X-ray images supports timely triage in resource-constrained clinical settings. This study evaluates a lightweight convolutional neural network (CNN) based on MobileNetV3-Small for binary chest X-ray classification under low computational budgets. A public dataset of 5,856 radiographs was split into stratified training, validation, and test sets and preprocessed using resizing, normalization, and geometric augmentation. On the held-out test set, the proposed model achieved an accuracy of 92.4%, sensitivity of 93.1%, and an F1-score of 92.6% with a 10.8 MB footprint, outperforming the VGG16 baseline in parameter efficiency while maintaining comparable diagnostic performance. These findings suggest that compact CNNs offer a practical basis for preliminary screening support on constrained hardware, although prospective multi-center validation remains necessary prior to clinical deployment.

**Keywords:** binary classification; chest X-ray; lightweight deep learning; MobileNetV3; pneumonia

*(Catatan: seluruh angka pada contoh di atas bersifat sintetis untuk demonstrasi format.)*
