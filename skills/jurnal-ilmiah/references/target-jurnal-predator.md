# Target Jurnal & Deteksi Indikator Jurnal Predator

> **Catatan penting:** Tidak ada alat otomatis yang bisa memvonis sebuah jurnal sebagai predator secara mutlak. Gunakan daftar periksa di bawah dan `scripts/predatory_check.py` sebagai **indikator awal**, lalu verifikasi manual pada basis data resmi.

## 1. Jalur Jurnal Nasional (Indonesia)

- **SINTA** (`https://sinta.kemdiktisaintek.go.id`): cek peringkat akreditasi S1–S6 dan masa berlaku SK.
- **Garuda** (`https://garuda.kemdiktisaintek.go.id`) & **ARJUNA**: cek arsip terbitan dan rekam jejak editorial.
- **Template OJS:** unduh template resmi (biasanya `.docx`), periksa apakah **abstrak bilingual** (ID + EN) wajib — hampir seluruh jurnal SINTA mewajibkannya.

## 2. Jalur Jurnal Internasional

- **Scopus / Scimago (Q1–Q4):** verifikasi status indeks **aktif** (bukan *discontinued*) di `https://www.scopus.com/sources` dan `https://www.scimagojr.com`.
- **Web of Science (WoS):** cek di Master Journal List (`https://mjl.clarivate.com`).
- **DOAJ:** untuk jurnal *open access*, verifikasi di `https://doaj.org`.

## 3. Tanda Peringatan Jurnal Predator (*Red Flags*)

Waspadai jika muncul beberapa indikator sekaligus:
- Email undangan *call for papers* dengan pujian berlebihan atau meminta naskah lintas disiplin.
- Janji *acceptance* atau *peer review* tidak wajar (mis. 1–7 hari untuk artikel riset penuh).
- Biaya **APC** disembunyikan lalu ditagih tiba-tiba setelah diterima, atau tidak masuk akal dibanding kualitas editorial.
- *Aims & scope* terlalu luas (menerima kedokteran, sastra, teknik, dan hukum dalam satu jurnal).
- Klaim indeks/metrik meragukan (*Global Impact Factor / GIF*, *SJIF*, *ICV*, *Cosmos*, *UIF*) alih-alih JIF Clarivate/Scopus CiteScore.
- Alamat kontak editor hanya memakai email gratis (`@gmail.com` / `@yahoo.com`) tanpa afiliasi institusi.
- Alur cek manual: **Think. Check. Submit.** (`https://thinkchecksubmit.org`) dan arsip *Beall's List* (hanya sebagai rujukan historis, bukan satu-satunya bukti).

Jalankan pengecekan cepat:
```bash
python scripts/predatory_check.py --name "Nama Jurnal" --issn 1234-5678 --apc-usd 1500 --review-days 3 --online
```

## 4. Berkas Pelengkap Saat Submit

- **Cover letter** singkat (judul, tujuan, kontribusi utama, orisinalitas, pernyataan tidak sedang diajukan ke jurnal lain).
- **Highlights** (bila diminta, mis. Elsevier): biasanya **3–5 butir**, masing-masing **≤ 85 karakter** termasuk spasi (indikasi umum).
- **Graphical abstract** (bila diminta atau opsional untuk visibilitas).
- **ORCID iD** seluruh penulis dan tautan repositori data/kode bila relevan.
