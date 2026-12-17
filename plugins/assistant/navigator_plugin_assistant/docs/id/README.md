# Asisten

Plugin assistant meminta Claude, model AI dari Anthropic, untuk menjelaskan berkas, menulis perintah shell untuk hal
yang Anda jelaskan, dan menulis pesan commit. Plugin ini hanya mengirim sesuatu ketika Anda memilih salah satu
perintahnya, dan sebelum permintaan pertama dalam sebuah sesi ia memberi tahu apa yang dikirimnya.

Anda memerlukan kunci API Anthropic, dari Claude Console (`console.anthropic.com`). Atur kunci itu di
`Opsi > Pengaturan > Asisten` dengan *Kunci API...*, atau di variabel lingkungan `ANTHROPIC_API_KEY`. Jika alat baris
perintah Anthropic sudah masuk (`ant auth login`), alat itu yang dipakai ketika tidak ada kunci yang diatur. Permintaan
ditagihkan ke akun pemilik kunci.

## Perintah

| Perintah | Di mana | Fungsinya |
|---|---|---|
| *Jelaskan berkas ini* | `Utilitas > Plugin > Asisten`, menu klik kanan sebuah berkas (di bawah *Plugin*) | Mengirim berkas di bawah kursor dan membuka penjelasan Claude di penampil: apa berkas itu, bagaimana susunannya, apa yang menonjol |
| *Ringkas berkas ini* | Sama | Inti berkas dalam beberapa kalimat dan poin-poin utamanya |
| *Perintah dari deskripsi...* | `Utilitas > Plugin > Asisten` | Menanyakan apa yang harus dilakukan perintah, lalu menaruh perintah yang ditulis Claude di baris perintah, dengan catatan yang menyebutkan fungsinya. **Perintah itu tidak dijalankan**: baca, ubah bila perlu, lalu tekan `Enter` sendiri |
| *Sarankan pesan (Asisten)...* | Menu `Git` di jendela Commit plugin git | Mengirim apa yang sudah di-stage (`git diff --cached`) dan menaruh pesan yang ditulis Claude di baris pesan. Sunting pesan itu sebelum Anda commit |

Jawaban *Jelaskan* dan *Ringkas* berupa halaman Markdown yang disimpan di direktori cache Navigator, sehingga Anda dapat
membukanya lagi dari `Riwayat Lihat Berkas`.

## Apa yang dikirim

- *Jelaskan* dan *Ringkas*: nama berkas dan teksnya. Untuk berkas yang lebih besar dari batas di pengaturan (awalnya
  256 KiB), Anda ditanya: Anda dapat mengirim bagian pertamanya atau tidak mengirim apa pun. Berkas biner tidak dikirim.
- *Perintah dari deskripsi*: apa yang Anda ketik, path direktori panel aktif, nama shell dan sistem operasi Anda. Tanpa
  nama berkas dan tanpa isi berkas.
- *Sarankan pesan*: perubahan yang sudah di-stage, sampai batas yang sama.

Permintaan pertama di setiap sesi Navigator bertanya sebelum mengirim, dengan menyebutkan apa yang dikirim dan modelnya.
Tidak ada yang dikirim ketika Navigator dimulai, ketika sebuah direktori didaftar, atau ketika Anda melihat berkas.

Ketika model menolak menjawab, Anda diberi tahu. Dengan Opus dan Sonnet, permintaan membawa fallback sisi server milik
Anthropic: jika satu model menolak karena alasan keamanan, model lain yang dipilih Anthropic menjawab sebagai gantinya,
dalam permintaan yang sama.

## Pengaturan

`Opsi > Pengaturan > Asisten`:

| Pengaturan | Fungsinya |
|---|---|
| *Model* | Claude Opus 5.5 (paling mampu, pada awalnya), Sonnet 5.5 (lebih cepat, setengah harga) atau Haiku 5.5 (paling cepat dan paling murah) |
| *Upaya* | Seberapa banyak model berpikir sebelum menjawab. *Sedang* pada awalnya; *Tinggi* lebih lambat dan lebih mahal, *Rendah* lebih cepat |
| *Maks. berkas dikirim* | Batas, dalam KiB, yang di atasnya Anda ditanya tentang sebuah berkas |
| *Tanya sebelum permintaan pertama sesi* | Jika mati, tidak ada yang ditanyakan kecuali sebuah berkas terlalu besar |
| *Kunci API...* | Mengatur kunci, yang disimpan di keyring desktop ketika *Simpan di keyring* dicentang, atau di `navigator.ini` sebagai teks biasa. Kunci kosong menghapusnya. Baris di sampingnya menyebutkan dari mana kunci yang dipakai berasal |
