# jurnal-ilmiah — Claude Skill untuk Penulisan Jurnal Ilmiah (ID & EN)

Skill [Claude](https://claude.com) untuk menulis, merevisi, dan menerjemahkan artikel jurnal ilmiah dalam **Bahasa Indonesia** dan **English**.

*A Claude skill for writing, revising, and translating scientific journal articles in Indonesian and English.*

## Fitur

- Struktur **IMRaD** lengkap: judul, abstrak bilingual, kata kunci, pendahuluan (research gap & novelty), metode, hasil, pembahasan, kesimpulan
- Gaya baku **EYD V / KBBI** dan **academic English** (tense, hedging, kesalahan umum penulis Indonesia)
- **Phrasebank** dua bahasa
- Sitasi **APA 7, IEEE, Harvard, Vancouver** + verifikasi DOI via Crossref
- Panduan target jurnal **SINTA/Garuda** dan **Scopus/WoS**, deteksi jurnal predator
- Template **response to reviewers**, checklist sebelum submit, konversi skripsi → artikel
- Aturan integritas: tidak mengarang referensi, DOI, maupun hasil

## Instalasi

### Claude Code (sebagai plugin)

```
/plugin marketplace add nazaa-arch/jurnal-ilmiah-skill
/plugin install jurnal-ilmiah@jurnal-ilmiah-skill
```

### Claude Code (manual)

Salin folder `skills/jurnal-ilmiah` ke `~/.claude/skills/`:

```bash
git clone https://github.com/nazaa-arch/jurnal-ilmiah-skill.git
cp -r jurnal-ilmiah-skill/skills/jurnal-ilmiah ~/.claude/skills/
```

### Claude.ai / Claude Desktop

Zip folder `skills/jurnal-ilmiah`, lalu unggah di **Settings → Capabilities → Skills**.

## Pemakaian

Panggil `/jurnal-ilmiah` atau cukup minta, misalnya:

- "Buatkan outline artikel jurnal SINTA 3 tentang klasifikasi citra dengan CNN"
- "Terjemahkan abstrak ini ke English yang akademis"
- "Bantu balas komentar reviewer ini"

> Selalu ikuti gaya selingkung jurnal tujuan. Angka pedoman (batas similarity, jumlah referensi, panjang abstrak) bersifat umum.

## Lisensi

MIT
