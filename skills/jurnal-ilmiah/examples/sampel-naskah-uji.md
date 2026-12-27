# Deteksi Ringan Anomali pada Citra Medis Menggunakan Arsitektur CNN

## Abstrak

Klasifikasi otomatis pada citra medis sangat penting untuk mempercepat proses skrining awal di layanan kesehatan primer. Penelitian ini bertujuan merancang model pembelajaran mesin ringan berbasis *convolutional neural network* (CNN) untuk klasifikasi citra secara efisien pada perangkat berdaya rendah. Metode yang digunakan mencakup pra-pemrosesan citra, augmentasi data, dan pelatihan silang lima lipatan pada dataset sintetis berisi 1.200 sampel. Hasil evaluasi menunjukkan bahwa model mencapai akurasi 91,2% dengan waktu inferensi 18 ms per citra, lebih efisien dibanding baseline konvensional. Kesimpulannya, arsitektur ringan ini berpotensi mendukung sistem skrining awal, meskipun pengujian lanjutan pada data klinis lintas rumah sakit tetap diperlukan sebelum implementasi nyata.

**Kata kunci:** citra medis; CNN ringan; efisiensi komputasi; klasifikasi otomatis

## Abstract

Automated classification of medical images is essential to accelerate preliminary screening in primary healthcare settings. This study aims to design a lightweight machine learning model based on a convolutional neural network (CNN) for efficient image classification on low-power devices. The method includes image preprocessing, data augmentation, and five-fold cross-validation on a synthetic dataset of 1,200 samples. Evaluation results show that the model achieved an accuracy of 91.2% with an inference time of 18 ms per image, outperforming the conventional baseline in computational efficiency. In conclusion, this lightweight architecture may support preliminary screening systems, although further validation on multi-center clinical data remains necessary before real-world deployment.

**Keywords:** automated classification; computational efficiency; lightweight CNN; medical imaging

## Pendahuluan

Pemanfaatan *convolutional neural network* (CNN) untuk analisis citra medis telah berkembang pesat dalam beberapa tahun terakhir (Sari & Putra, 2023). Namun, sebagian besar arsitektur modern menuntut sumber daya komputasi tinggi sehingga sulit diterapkan di fasilitas kesehatan primer (Wijaya et al., 2022). Oleh karena itu, penelitian ini mengusulkan desain CNN ringan yang tetap mempertahankan akurasi tinggi dan latensi rendah.

## Metode

Data sintetis berjumlah 1.200 citra dibagi menggunakan validasi silang lima lipatan. Pra-pemrosesan meliputi perubahan ukuran citra dan normalisasi intensitas piksel. Kinerja model dievaluasi dengan metrik akurasi, presisi, *recall*, *F1-score*, dan waktu inferensi rata-rata.

## Hasil dan Pembahasan

Model yang diusulkan mencapai akurasi 91,2% dengan waktu inferensi rata-rata 18 ms per citra. Temuan ini sejalan dengan penelitian Sari & Putra (2023) yang menunjukkan bahwa efisiensi parameter dapat dicapai tanpa penurunan kinerja drastis. Keterbatasan utama studi ini adalah penggunaan dataset sintetis yang belum merepresentasikan variasi alat akuisisi klinis.

## Kesimpulan

Arsitektur CNN ringan yang dirancang mampu mencapai keseimbangan antara akurasi dan efisiensi komputasi pada pengujian sintetis. Penelitian selanjutnya disarankan memvalidasi model menggunakan dataset klinis multi-senter dan uji prospektif.

## Deklarasi Etika, Pendanaan, dan Penggunaan AI

Penelitian ini menggunakan data sintetis tanpa subjek manusia. Tidak terdapat konflik kepentingan maupun pendanaan eksternal khusus. Selama penyusunan contoh naskah uji ini, tidak ada klaim eksperimen klinis nyata yang dibuat.

## Daftar Pustaka

Sari, D. P., & Putra, A. R. (2023). Contoh evaluasi arsitektur CNN ringan untuk klasifikasi citra (entri sintetis uji). Jurnal Uji Informatika, 12(1), 10–20.

Wijaya, B., Santoso, R., & Lestari, N. (2022). Studi simulasi efisiensi inferensi pada perangkat tepi (entri sintetis uji). Jurnal Rekayasa Sistem Uji, 8(2), 45–56.
