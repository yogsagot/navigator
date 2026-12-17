# Pembantu

Pemalam assistant meminta Claude, model AI Anthropic, menerangkan fail, menulis arahan shell untuk apa yang anda
huraikan, dan menulis mesej commit. Ia menghantar sesuatu hanya apabila anda memilih salah satu arahannya, dan ia
menyatakan apa yang dihantarnya sebelum permintaan pertama sesuatu sesi.

Anda memerlukan kunci API Anthropic, daripada Claude Console (`console.anthropic.com`). Tetapkannya dalam
`Pilihan > Tetapan > Pembantu` dengan *Kunci API...*, atau dalam pemboleh ubah persekitaran `ANTHROPIC_API_KEY`. Jika
alat baris arahan Anthropic telah log masuk (`ant auth login`), alat itu digunakan apabila tiada kunci ditetapkan.
Permintaan dibilkan kepada akaun pemilik kunci.

## Arahan

| Arahan | Di mana | Apa yang dilakukannya |
|---|---|---|
| *Terangkan fail ini* | `Utiliti > Pemalam > Pembantu`, menu klik kanan fail (di bawah *Pemalam*) | Menghantar fail di bawah kursor dan membuka penerangan Claude dalam pemapar: apakah fail itu, bagaimana ia disusun, apa yang menonjol |
| *Ringkaskan fail ini* | Sama | Intipati fail dalam beberapa ayat dan perkara utamanya |
| *Arahan daripada keterangan...* | `Utiliti > Pemalam > Pembantu` | Bertanya apa yang patut dilakukan oleh arahan itu, dan meletakkan arahan yang ditulis Claude pada baris arahan, dengan catatan yang menyatakan apa yang dilakukannya. **Ia tidak dijalankan**: bacanya, ubahnya jika perlu, dan tekan `Enter` sendiri |
| *Cadangkan mesej (Pembantu)...* | Tetingkap Commit pemalam git, menu `Git` | Menghantar apa yang di-stage (`git diff --cached`) dan meletakkan mesej yang ditulis Claude pada baris mesej. Suntingnya sebelum anda commit |

Jawapan *Terangkan* dan *Ringkaskan* ialah halaman Markdown, disimpan dalam direktori cache Navigator, supaya anda boleh
membukanya semula daripada `Sejarah Lihat Fail`.

## Apa yang dihantar

- *Terangkan* dan *Ringkaskan*: nama fail dan teksnya. Bagi fail yang lebih besar daripada had dalam tetapan (256 KiB
  pada mulanya), anda ditanya: anda boleh menghantar bahagian pertamanya atau tiada apa-apa. Fail binari tidak
  dihantar.
- *Arahan daripada keterangan*: apa yang anda taip, laluan direktori panel aktif, nama shell anda dan sistem
  pengendalian anda. Tiada nama fail dan tiada kandungan fail.
- *Cadangkan mesej*: perubahan yang di-stage, sehingga had yang sama.

Permintaan pertama setiap sesi Navigator bertanya sebelum menghantar, dengan menyatakan apa yang dihantar dan
modelnya. Tiada apa-apa dihantar apabila Navigator bermula, apabila direktori disenaraikan, atau apabila anda melihat
fail.

Apabila model enggan menjawab, anda diberitahu. Dengan Opus dan Sonnet, permintaan membawa sandaran sebelah pelayan
Anthropic: jika satu model enggan atas sebab keselamatan, model lain yang dipilih Anthropic menjawab sebagai gantinya,
dalam permintaan yang sama.

## Tetapan

`Pilihan > Tetapan > Pembantu`:

| Tetapan | Apa yang dilakukannya |
|---|---|
| *Model* | Claude Opus 5.5 (paling berkemampuan, pada mulanya), Sonnet 5.5 (lebih pantas, separuh harga) atau Haiku 5.5 (paling pantas dan paling murah) |
| *Usaha* | Sejauh mana model berfikir sebelum menjawab. *Sederhana* pada mulanya; *Tinggi* lebih perlahan dan lebih mahal, *Rendah* lebih cepat |
| *Maks. fail dihantar* | Had, dalam KiB, yang melebihinya fail akan ditanya |
| *Tanya sebelum permintaan pertama sesi* | Mati: tiada apa-apa ditanya melainkan fail terlalu besar |
| *Kunci API...* | Menetapkan kunci, disimpan dalam keyring desktop apabila *Simpan di keyring* ditanda, jika tidak dalam `navigator.ini` sebagai teks biasa. Kunci kosong membuangnya. Baris di sebelahnya menyatakan dari mana datangnya kunci yang digunakan |
