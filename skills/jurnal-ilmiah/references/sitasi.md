# Panduan Sitasi, Daftar Pustaka & Verifikasi Referensi

> **Aturan emas:** Gaya sitasi harus mengikuti template jurnal target. Angka jumlah referensi maupun proporsi sumber primer/mutakhir di bawah adalah **indikasi umum**.

## 1. Memilih Gaya Sitasi

| Gaya | Bidang umum | Format dalam teks |
| --- | --- | --- |
| **APA 7** | Sosial, pendidikan, ekonomi, psikologi, banyak jurnal SINTA | `(Sari & Putra, 2023)` · 3+ penulis: `(Wijaya et al., 2022)` atau `(Wijaya dkk., 2022)` |
| **IEEE** | Teknik, informatika, elektro, ilmu komputer | `[1]`, `[1, 2]`, `[1]–[3]` (urut kemunculan pertama) |
| **Harvard** | Bisnis, manajemen, sains terapan | `(Sari and Putra, 2023)` |
| **Vancouver** | Kedokteran, kesehatan, farmasi | `[1]` atau superskrip ¹ (urut kemunculan) |

## 2. Contoh Entri Jurnal

### APA 7
- Dalam teks: *(Sari & Putra, 2023)* atau naratif *Sari dan Putra (2023)*. Untuk 3+ penulis langsung singkat sejak sitasi pertama: *(Wijaya et al., 2022)*. Gunakan *dkk.* hanya jika template jurnal Indonesia memintanya secara konsisten.
- Daftar pustaka (urut abjad):
  ```
  Penulis, A. A., & Penulis, B. B. (Tahun). Judul artikel dengan huruf kapital hanya di awal kalimat. Nama Jurnal, Volume(Nomor), halaman–halaman. https://doi.org/10.xxxx/xxxxx
  ```

### IEEE
- Dalam teks: `[1]`, `[2, 3]`, `[4]–[6]`.
- Daftar pustaka (urut kemunculan):
  ```
  [1] A. Penulis, B. Penulis, and C. Penulis, "Judul artikel," *Nama Jurnal*, vol. x, no. x, pp. xx–xx, Bulan Tahun, doi: 10.xxxx/xxxxx.
  ```

### Harvard
```
Penulis, A.A. dan Penulis, B.B. (Tahun) 'Judul artikel', *Nama Jurnal*, vol. x, no. x, hlm. xx–xx. doi: 10.xxxx/xxxxx.
```

### Vancouver
```
1. Penulis AA, Penulis BB. Judul artikel. Singkatan Jurnal. Tahun;Vol(No):hal–hal. doi:10.xxxx/xxxxx.
```

## 3. Kualitas & Komposisi Sumber (Indikasi Umum)

- **Jurnal SINTA** sering mensyaratkan minimal **15–25 referensi** dengan proporsi **sumber primer ≥ 80%** (artikel jurnal/prosiding terindeks) dan **kemutakhiran ≤ 5–10 tahun terakhir**.
- **Scopus/WoS** umumnya mengharapkan sitasi primer yang relevan dan mutakhir; hindari bergantung pada blog, Wikipedia, atau materi kuliah tanpa peer-review.
- Sertakan **DOI** dalam format URL penuh (`https://doi.org/...`) atau sesuai template jurnal bila tersedia.

## 4. Manajemen & Verifikasi Otomatis

- Sarankan penggunaan **Zotero**, **Mendeley**, atau **JabRef** dengan ekspor **BibTeX (`.bib`)** agar konsisten.
- Jangan pernah menebak nomor volume, halaman, tahun, atau DOI. Verifikasi via:
  1. `python scripts/check_reference_consistency.py naskah.md --style auto`
  2. `python scripts/check_doi.py naskah.md` (memanggil `https://api.crossref.org/works/<DOI>` dan mencocokkan tahun + nama belakang penulis pertama dengan entri daftar pustaka)
  3. Pencarian manual di Crossref, Google Scholar, Garuda, atau halaman penerbit resmi jika DOI tidak tersedia.

Jika sebuah klaim membutuhkan rujukan namun belum ada sumber yang terverifikasi, **tandai `[PERLU SITASI]` / `[CITATION NEEDED]`**.
