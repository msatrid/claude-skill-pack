---
name: drama-video-generate
description: "Generate a finished vertical drama short from a judged script + still frames: frame/timing spec (17-30 frames, ~2s per frame, hard cuts, Ken Burns per scene, no interpolation between AI stills), still-image motion techniques for hero shots (depth-map 2.5D parallax, camera shake, rack focus, whip-pan, cinemagraph, punch-in), multi-speaker VO, script-exact stable subtitles, builder-script workflow, and video-judge QC gates. Use AFTER the story passes drama-shorts-story-judge; this skill covers assembly, not story writing."
---

# Drama Video Generate — Merakit Video Drama Pendek dari Frame Diam

Skill produksi: mengubah skrip yang sudah lolos judge + sekumpulan frame gambar diam menjadi video drama vertikal jadi (MP4), lengkap dengan suara dialog, subtitle, SFX, dan QC. Pasangan skill ini adalah `drama-shorts-story-judge` (menilai & menulis cerita) — urutannya selalu: **cerita lolos judge → frame siap → rakit dengan skill ini → QC → deliver MP4**.

Format baku: vertikal 9:16, 1080×1920, durasi 30–60 detik.

## 1. Prasyarat — jangan mulai sebelum ini beres

- Cerita sudah dinilai dengan `drama-shorts-story-judge` dan **lolos semua gate** (hook ≥8,5; total tertimbang ≥7,5; tidak kena red flag). Cerita yang belum lolos tidak boleh dirakit — perbaiki naskah dulu, bukan editnya.
- Skrip per scene sudah final: pembagian scene, dialog per tokoh, cue SFX per scene, teks overlay hook, teks penutup.
- Frame gambar sudah digenerate mengikuti character sheet / location sheet / prop sheet dari skrip (tokoh, kostum, lokasi, prop kunci konsisten antar frame).
- Jumlah frame mengikuti spek di bagian 2. Kalau frame kurang/lebih dari spek, sesuaikan di skrip dulu, jangan paksa di edit.

## 1A. Standar generate frame (wajib — frame menentukan kualitas akhir)

Teknik gerak di bagian 3 hanya sekuat frame sumbernya. Frame yang datar, wajahnya drift, atau cahayanya tidak konsisten tidak bisa diselamatkan di edit. Standar ini berlaku untuk semua generate frame drama, siapa pun agent yang menggenerate:

**Konsistensi tokoh**
- Buat **character sheet dulu** sebelum generate scene: 1 gambar referensi per tokoh (wajah depan + ekspresi dasar). Pakai gambar itu sebagai **reference image** di setiap generate berikutnya (tool yang mendukung referensi gambar wajib memakainya).
- Kunci **deskripsi tokoh sebagai kalimat tetap** (umur, rambut, pakaian, ciri khas) yang ditempel persis di semua prompt. Jangan parafrase antar prompt — itu sumber utama wajah drift.
- **Hewan/prop berulang juga tokoh**: hewan atau prop kunci yang muncul di >1 frame wajib punya deskripsi terkunci sendiri (warna, ukuran, ciri khas) yang ditempel di semua prompt tempat ia muncul. Pelajaran a past production (2026-12-02): hanya 2 tokoh manusia yang dikunci → kucing berubah hitam/oren dan ukurannya drift antar frame.

**Komposisi ramah parallax**
- Minta **3 lapisan kedalaman**: foreground (benda dekat kamera, boleh agak blur), subjek di tengah, background jauh. Contoh pola: over-the-shoulder, benda di depan frame, ruangan berlapis. Shot subjek nempel tembok = parallax mati, hindari.
- Sisakan **margin di sekeliling subjek** (generate lebih lebar, crop belakangan) — parallax menggeser lapisan belasan piksel; subjek mepet tepi akan sobek.
- Frame harus **tajam, tanpa motion blur bawaan** — blur dari generate membuat warp terlihat kotor.

**Coverage per scene**
- Per scene minimal: **1 wide** (establishing), **1 medium**, **1 close-up reaksi**, **1 insert detail** (properti kunci cerita). Semua shot berjarak sama = drama terasa datar.
- Generate **2–3 varian per beat**, pilih yang terbaik. Jangan pakai hasil generate pertama begitu saja.
- **Lokasi disebut eksplisit per frame** (mis. TERAS / DALAM KAMAR / KOLONG KASUR), tidak pernah satu frasa lokasi untuk semua frame. Pelajaran a past production (2026-12-02): semua beat "di dalam kamar" tergenerate di teras yang sama karena prompt hanya menyebut satu lokasi.

**Cahaya, warna, dan hal teknis**
- Tempel **frasa cahaya + palet tetap** di semua prompt (waktu, sumber cahaya, palet warna) agar semua frame terasa satu film.
- **Dilarang meminta teks/tulisan di dalam gambar** — teks ditambah di edit (subtitle/overlay); teks hasil generate pasti typo. Tulis eksplisit **"no signs, no name plates, no text"** di setiap prompt: papan nama pintu adalah teks yang paling sering lolos (a past production, 2026-12-02).
- Rasio **9:16 native**, resolusi tertinggi yang tersedia. Frame hero (hook, reveal, penutup) di-upscale dulu sebelum di-warp bila tool upscale tersedia.
- Penamaan & serah terima: `frame-01` … `frame-NN` berurutan sesuai skrip, dikirim sebagai satu ZIP (+ `script.md` bila skrip belum ada di sisi perakit).

## 2. Spek frame & timing

- **Jumlah frame:** 17–30 frame untuk 30–60 detik. Default kita: **30 frame / 60 detik, tahan ±2 detik per frame mengikuti dialog** (frame berisi baris dialog ditahan selama baris itu diucapkan + jeda napas; frame reaksi boleh lebih singkat). Untuk 30 detik pakai 17–20 frame dengan logika yang sama.
- **Pemetaan frame:** 1 frame per baris dialog + 1 frame reaksi per scene. Scene baku ±10 detik (5–6 scene per video).
- **Transisi:** hard cut antar frame sebagai default. Crossfade 0,3–0,5 detik **hanya di batas scene**, tidak pernah berantai antar frame dalam satu scene.
- **Gerak kamera dasar:** Ken Burns maksimal 5–8% total **per scene**, satu arah per scene (push-in ATAU pull-out ATAU pan) — bukan per frame, jangan ganti arah di tengah scene.
- **Komposisi dikunci per scene.** Posisi tokoh/kamera konsisten dalam satu scene; perubahan sudut hanya lewat frame baru yang memang digenerate begitu.
- **Dilarang interpolasi/morphing antar still AI.** Jangan menghaluskan perpindahan antar dua gambar AI yang digenerate terpisah (hasilnya wajah meleleh dan konsistensi rusak). Perpindahan antar frame selalu cut, bukan blend gerak.
- **Canvas:** 1080×1920, scale-to-fit, **jangan stretch**. Frame sumber beda rasio → crop aman (jaga wajah & prop kunci tetap di frame) atau letterbox dengan latar blur dari frame yang sama.
- **30 fps** untuk hasil akhir.

## 3. Teknik gerak gambar diam (still-image motion) — untuk shot kunci saja

Teknik-teknik ini membuat frame diam terasa hidup seperti video sungguhan. Biaya rendernya mahal (orde 30–37 detik render per 1 detik video yang diolah), jadi **hanya untuk 3–4 shot kunci per video**: hook (frame 1), satu shot hero/emosi, reveal/payoff, dan penutup. Frame lain cukup Ken Burns biasa.

| Teknik | Pakai kapan | Cara singkat |
|---|---|---|
| Depth-map 2.5D parallax | Hook & penutup; shot dengan foreground/background jelas | Buat depth map dari frame, pisahkan lapisan depan/belakang, geser lapisan dengan kecepatan beda saat kamera bergerak pelan. Efek "slider" paling meyakinkan dari semua teknik ini. |
| Camera shake | Momen kaget, jatuh, ledakan emosi | Goyangan kecil 2–4 frame di titik kejadian, lalu stabil lagi. Jangan shake sepanjang shot. |
| Rack focus | Reveal prop/bukti (ponsel, surat, layar) | Fokus berpindah dari tokoh ke prop (atau sebaliknya) dalam satu shot: blur bergeser mengikuti titik cerita. |
| Whip-pan transition | Pindah scene yang energik (kejar, banting pintu) | Pan cepat dengan motion blur di batas scene menggantikan crossfade. Satu arah, jangan bolak-balik. |
| Cinemagraph overlay | Shot atmosfer (debu, asap, hujan, api lilin) | Sebagian besar frame diam, satu elemen bergerak loop (partikel debu melayang, asap tipis). Subtil — kalau terlihat "efek", kurangi. |
| Punch-in | Reveal & reaksi kunci | Potong ke crop lebih ketat di tengah shot (zoom digital mendadak 10–20%) tepat di kata/kejadian penting. |
| Ken Burns drift | Semua shot non-kunci | Zoom/pan sangat pelan, total 5–8% per scene, satu arah (lihat bagian 2). |

**Guardrail kualitas:** kalau teknik mahal gagal QC (parallax robek, wajah distorsi, gerakan terasa palsu), **fallback ke Ken Burns biasa untuk shot itu dan catat alasannya di log build**. Efisiensi tidak boleh menurunkan kualitas — shot yang bersih dengan Ken Burns lebih baik daripada parallax yang rusak.

## 3A. Checklist sutradara (adaptasi 2026-12-02 dari "Master Creative & Video Skill")

Prompt persona "sutradara Hollywood" yang beredar itu 80% kata sifat tanpa teknik yang bisa dieksekusi — tapi empat hal di dalamnya layak jadi checklist konkret kita:

**Pecah scene jadi 5 fase.** Setiap scene direncanakan sebagai: *introduction* (siapa/di mana) → *anticipation* (sesuatu akan terjadi) → *main action* (kejadian inti) → *reaction* (wajah tokoh merespons) → *conclusion* (akibat/hook ke scene berikutnya). Kalau satu fase hilang, scene terasa loncat — cek ini saat menulis shot list, sebelum generate frame.

**Bahasa gerak fisik untuk prompt klip (Flow/PixVerse).** Saat meminta klip bergerak, tulis geraknya dengan kosakata fisika, bukan "bergerak natural": *anticipation* (ancang-ancang sebelum aksi), *follow-through* (baju/rambut menyusul berhenti), *weight shift* (berat badan berpindah), *momentum* (gerakan melambat/mempercepat wajar). Ini yang membedakan gerak meyakinkan dari gerak robotik.

**Nama gerakan kamera yang eksplisit.** Sebut gerakannya dengan nama di prompt/shot list: tracking shot, handheld, POV, drone/aerial, push-in, pull-out, pan, tilt. Satu gerakan dominan per shot; jangan campur dua arah dalam satu shot (selaras aturan Ken Burns satu arah per scene di bagian 2).

**Dua cek QC tambahan (di luar video judge).** (1) *Anatomi frame generate*: tangan/jari/kaki utuh, tidak ada anggota tubuh ganda — frame cacat anatomi diganti varian lain, bukan ditambal di edit. (2) *Kontinuitas ruang*: posisi tokoh dan arah pandang/gerak konsisten antar cut dalam satu scene (tokoh tidak teleport sisi frame tanpa alasan).

Yang **tidak** diadopsi dari prompt itu: klaim kemampuan yang tidak kita miliki (video-to-video, motion control, lip-sync presisi, resolusi ekstrem) — prompt tidak menciptakan kemampuan; larangan gaya kartun (format kita justru stickman); dan larangan watermark (watermark "Racun Daily" disengaja). Prinsip yang sudah kita pegang dan sejalan: jangan pernah mengklaim kemampuan yang tidak tersedia.

## 4. Suara (VO dialog + SFX + musik)

- **Dialog multi-speaker**, satu suara berbeda per tokoh yang berbicara (maks 3 tokoh berbicara per video). Baris dialog diucapkan persis seperti teks skrip.
- **Stack VO:** Gemini TTS sebagai utama (suara perempuan/laki-laki sesuai tokoh, Bahasa Indonesia). **Fallback Kokoro** (lokal/gratis) bila Gemini kena kuota/error — fallback dicatat di laporan build, tidak menghalangi produksi. Piper hanya pilihan terakhir.
- **Timing:** tiap baris dialog ditempatkan pada frame/scene-nya, dengan jeda napas natural antar baris. Musik berhenti/terpotong di baris hook adalah trik yang terbukti menahan penonton — pakai bila cocok.
- **SFX per cue skrip:** ikuti catatan SFX per scene di skrip (langkah panik, pintu, kamera, jatuh, hening di reveal, dst). Sumber: library SFX lokal yang lisensinya bersih, atau sintesis sederhana (tone/noise) bila tidak ada. Musik hanya dari sumber yang lisensinya terverifikasi per track.
- **Loudness:** loudnorm ke **-14 LUFS**, true peak aman di bawah -1 dBTP.

## 5. Subtitle & teks layar (aturan ketat)

- **Teks subtitle = teks skrip persis.** Jangan pernah memakai hasil transkripsi otomatis mentah sebagai teks subtitle (drift kata merusak sinkronisasi).
- **Tampilkan sebagai frasa utuh yang stabil** selama durasi barisnya. Gaya pilihan: frasa penuh terlihat dengan **warna kata berubah sinkron mengikuti suara**. Fallback: frasa stabil polos. **Dilarang** karaoke kata-per-kata yang muncul/berkedip (pop-in/flash) di semua video.
- **Overlay hook:** teks curiosity-gap di 1–3 detik pertama (pertanyaan/klaim yang hanya terjawab dengan menonton sampai akhir), selaras dengan baris pertama.
- **Teks penutup:** satu baris penutup/loop di 2–3 detik terakhir sesuai skrip.
- Subtitle harus terbaca di layar ponsel: ukuran cukup besar, kontras aman (outline/shadow), margin aman dari tepi dan dari UI platform.

## 6. Alur build

1. **Builder script dulu (scripts-first).** Pekerjaan rakitan yang berulang = script tersimpan yang bisa dipakai ulang dan terparameter (folder frame, file skrip, output). Agent hanya menjalankan, memverifikasi, dan melaporkan pengecualian — bukan merakit manual langkah demi langkah setiap kali.
2. Render per scene, lalu gabung. Simpan opsi untuk melewati render scene yang tidak berubah (iterasi cepat untuk perbaikan audio/subtitle saja).
3. **Spot-check 2–4 frame hasil render** (hook, reveal, penutup) sebelum final: cek keterbacaan subtitle, konsistensi tokoh, kualitas gerak teknik mahal.
4. **QC dengan video judge.** Gate: skor teknis ≥75; hook ≥8,5 (frame-1 konflik + baris pertama ≤6 kata/klaim berani + overlay curiosity-gap). Hook gagal → perbaiki **hook saja** di edit (frame pertama, overlay, timing baris pertama), maks 3 rewrite, lalu kirim dengan catatan. Kegagalan judge AI (outage/kuota) tidak pernah menghalangi pengiriman — catat dan lanjut.
5. **Deliver MP4.** Posting adalah langkah terpisah yang butuh persetujuan user. 

## 7. Checklist import untuk agent penerima

- Taruh folder skill ini di folder custom-skills agent kamu (`custom-skills/drama-video-generate/SKILL.md`), dan impor juga skill pasangannya `drama-shorts-story-judge` — skill ini mengasumsikan cerita sudah lolos judge di sana.
- Tools minimum: **ffmpeg** (rakit, Ken Burns, loudnorm), **satu jalur TTS** (Gemini TTS atau Kokoro lokal), dan untuk parallax: **tool depth-map** apa pun yang tersedia di mesinmu (opsional — tanpa itu, pakai Ken Burns + punch-in saja).
- Yang perlu diadaptasi ke setup kamu: jalur TTS yang benar-benar kamu punya (verifikasi kuota/saldo dulu sebelum mengandalkan satu provider), library SFX/musik berlisensi bersih milikmu, dan tool judge QC yang kamu pakai (gate angkanya yang penting: teknis ≥75, hook ≥8,5).
- Yang jangan diubah: aturan subtitle (teks skrip persis, frasa stabil, tanpa flash), larangan interpolasi antar still AI, hard cut sebagai default, dan guardrail fallback kualitas di bagian 3.
