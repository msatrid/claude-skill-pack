# Prompt Video

## Tulis prompt yang jelas dan lengkap

- Mulai dari subjeknya: siapa atau apa yang terlihat, sedang apa, dan di mana.
- Tulis durasi, format layar, dan suasana yang diinginkan, misalnya video pendek vertikal dengan suasana malam yang tenang.
- Jelaskan kamera dengan kata-kata sendiri: diam di tripod, tanpa gerakan, tanpa zoom, atau gerakan pelan yang jelas arahnya.
- Jelaskan suara yang diinginkan: suara lingkungan, narasi, atau tanpa suara sama sekali, dan sebutkan apa yang tidak boleh ada, misalnya musik atau suara mendadak.

## Jaga satu prompt untuk satu adegan

- Satu prompt hanya untuk satu adegan dan satu suasana.
- Jangan campur dua adegan, dua suasana, atau dua gaya gambar dalam satu prompt.
- Kalau hasilnya tidak sesuai, ubah satu hal saja dalam prompt, lalu coba lagi, supaya jelas apa yang membuat perbedaan.
- Tulis ulang prompt yang berhasil dan simpan, supaya bisa dipakai lagi dengan subjek yang berbeda.

## Struktur prompt enam bagian (ditambahkan 2026-12-04)

Untuk generation Flow/PixVerse/Dreamina, susun prompt sebagai enam blok
berurutan (teknik diadaptasi dari masonmosen/muse-video-prompt-skill, MIT —
analisis di `the skill-hunter analysis notes`).
Video bawaan Muse sedang terblokir region untuk kita, jadi struktur ini
dipakai untuk generator kita yang aktif:

1. **Format** — durasi dan aspek rasio, ditulis di baris pertama
   (mis. "video vertikal 9:16, 8 detik").
2. **Karakter/subjek** — siapa/apa yang tampil, dengan deskripsi fisik
   lengkap. Deskripsi ini dipakai **verbatim** (kata per kata sama) di
   setiap segmen video yang sama — menulis ulang deskripsi karakter
   adalah penyebab utama wajah/penampilan berubah antar segmen.
3. **Setting + beat bertimeline** — di mana adegan terjadi, lalu aksi
   ditulis sebagai beat per ~10 detik (0–10s: …, 10–20s: …) supaya
   model tahu urutan kejadian, bukan tumpukan kata sifat.
4. **Kamera** — bahasa kamera eksplisit: shot size (close-up/medium/wide),
   gerakan (diam, dolly-in pelan, pan kiri), dan apa yang harus tetap
   terlihat di frame.
5. **Suara + dialog** — suara lingkungan, musik, atau senyap; dialog
   ditulis persis kata-katanya bila ada. Bila tanpa suara, katakan
   eksplisit "tanpa audio".
6. **Restriksi** — daftar apa yang TIDAK boleh muncul/berubah: teks di
   layar, orang tambahan, perubahan wajah/pakaian, logo, transisi.
   Buat daftarnya generous; item yang pernah gagal di generation
   sebelumnya ditulis eksplisit. Constraint yang paling penting
   ("orangnya tidak boleh masuk frame") dijadikan paragraf tersendiri —
   constraint yang diselipkan lemah cenderung diabaikan model.

Varian pola yang sama: **POV lifestyle** (kamera = mata subjek, tangan
terlihat), **talking-head** (satu karakter bicara ke kamera, latar
tetap), **multi-segmen** (video >10 detik dipecah jadi segmen-segmen
yang digabung).

**Header kontinuitas multi-segmen:** setiap segmen lanjutan dibuka
dengan satu baris penanda, mis. "Segmen 2 dari video 30 detik —
lanjutkan karakter, lokasi, dan cahaya yang sama persis dari segmen
sebelumnya." Deskripsi karakter di segmen lanjutan tetap verbatim dari
segmen 1; yang berubah hanya beat aksinya.

Catatan model (disimpan untuk nanti): video bawaan Muse punya batas
keras ~10 detik per generation, tidak menerima input audio, dan nama
file referensi wajib ASCII — relevan hanya bila blok region terangkat;
untuk Flow/PixVerse/Dreamina, ikuti batas masing-masing platform.

## Periksa hasil sebelum lanjut

- Periksa apakah durasi, gerakan kamera, dan suara sudah sesuai dengan yang diminta.
- Periksa apakah ada transisi, teks, atau suara tambahan yang tidak diminta.
- Kalau ada yang tidak sesuai, perbaiki promptnya, bukan dengan meminta hasil yang sama berulang kali tanpa perubahan.
- Untuk video berseri, pakai pola prompt yang sama di setiap episode dan ubah hanya isi adegannya.

## Batas yang perlu diingat

- Tulis prompt dengan bahasa yang konsisten dalam satu video, jangan campur bahasa di tengah prompt.
- Jangan meminta video yang meniru orang sungguhan, meniru karya orang lain, atau menampilkan identitas orang lain.
- Prompt yang baik menjelaskan apa yang terlihat dan terdengar, bukan memerintah alat untuk melanggar batasannya.

## Tambang teknik dari katalog prompt viral (ditambahkan 2026-12-03)

Skill `ai-video-prompts` (terpasang 2026-12-03 dari
aicodedecode/awesome-muse-skills, MIT) berisi 545 prompt nyata di balik
video viral: `a collected prompts dataset`
+ `prompts/<slug>.md`. Cara pakai untuk pipeline kita:

- **Filter dulu**: `model='gemini'` + tag `veo` untuk teknik bahasa
  kamera Flow/Veo (dolly-in, 35mm, shot list, koreografi subjek);
  kategori `explainer`/`motion` untuk lane HyperFrames (animasi sebagai
  kode: easing, layer, loop).
- **Ambil tekniknya, bukan kata-katanya**: ganti subjeknya, pertahankan
  cara prompt itu mendeskripsikan gerakan, timing, kamera, dan layer.
  Teknik berpindah antar model lebih baik daripada kalimat literal.
- **Kredit kreator** bila hasil terbit terlihat turunan jelas —
  `post_url` ada di setiap entri.
- Ingat: "viral" = survivorship bias. Pakai untuk craft, bukan jaminan.
