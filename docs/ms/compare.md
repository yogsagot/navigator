# Perbandingan

## Bandingkan direktori

*Panel > Bandingkan direktori* membandingkan fail dalam kedua-dua panel mengikut nama.

![Kotak Bandingkan direktori: apa yang dibandingkan, dan apa yang dilakukan pada fail yang berbeza](shots/compare-directories.svg)

- *Bandingkan saiz*, *Bandingkan masa*, *Bandingkan atribut* dan *Bandingkan kandungan* memilih apa yang menjadikan
  dua fail yang senama dikira sama. Hanya *Bandingkan kandungan* membaca fail, dan ia mengambil masa lebih lama.
- *Pilih* menandakan, dalam setiap panel, fail yang tiada padanan dalam yang satu lagi. Menyalin fail bertanda ke
  seberang menjadikan direktori yang satu lagi terkini.
- *Nyahpilih* membuang tanda daripada fail itu.
- *Tetingkap, rekursif* membandingkan direktori beserta segala isinya, dan membuka tetingkap Segerakkan.

## Segerakkan

Tetingkap Segerakkan menyenaraikan setiap fail yang hanya ada di satu sisi atau yang berbeza, dengan direktori
panel kiri di sebelah kiri. Setiap baris mempunyai tindakan: salin ke kanan, salin ke kiri, padam, atau langkau.
Tetingkap mencadangkan satu, dan menu *Segerakkan* menukarnya untuk baris di bawah kursor atau untuk semua baris
sekali gus.

![Tetingkap Segerakkan: tiga fail yang berbeza, setiap satu dengan arah ia akan disalin, serta saiz dan tarikh pada kedua-dua sisi](shots/synchronize.svg)

- *Segerakkan*, `F5`, melaksanakan tindakan itu, selepas bertanya.
- *Bandingkan fail*, `Enter` atau `F3`, menunjukkan dua fail pada baris itu bersebelahan.
- *Bandingkan lagi*, `Ctrl+R`, membaca kedua-dua direktori sekali lagi.
- *Paparkan hanya kiri*, *Paparkan hanya kanan*, *Paparkan berbeza* dan *Paparkan identik* memilih baris yang
  disenaraikan.
- *Paparan pepohon*, `Ctrl+T`, menyenaraikan baris sebagai pepohon direktori.
- *Pilihan* menetapkan cara fail dibandingkan, dan [mask fail](panels.md#topeng-fail) untuk fail yang diperiksa.

### Pilihan

*Pilihan* dalam tetingkap Segerakkan menetapkan apa yang dibandingkan dan caranya. *OK* membandingkan kedua-dua
direktori sekali lagi.

- *Mask fail* memilih fail yang diperiksa; kosong membandingkan semuanya. Corak dipisahkan dengan `;`. Tanda `-`
  sebelum corak mengecualikan failnya, dan `/` selepas corak menamakan direktori: `*.py;-.git/`.
- *Masa dianggap sama* menyatakan sejauh mana dua masa boleh berbeza: *Tepat, sehingga saat*, *Dalam 2 saat (FAT)*,
  atau *Dalam semenit (FTP)*.
- *Atau tepat sejam berbeza* turut menganggap masa yang berbeza satu jam sebagai sama, yang berlaku pada cakera
  FAT apabila waktu jimat siang bertukar.
- *Asimetri: kanan menjadi salinan kiri* mencadangkan memadam apa yang hanya ada pada sisi kanan, dan menyalin
  setiap fail yang berbeza ke kanan, mana-mana yang lebih baharu.

## Bandingkan fail

*Fail > Bandingkan fail* menunjukkan dua fail bersebelahan dengan perbezaannya ditandakan. Ia mengambil dua fail
bertanda di panel aktif. Jika tiada yang ditandakan, ia mengambil fail di bawah kursor dan fail yang senama di
panel satu lagi, atau, apabila tiada yang senama, fail di bawah kursor panel satu lagi.

![Dua versi sebuah fail bersebelahan, baris yang berubah dan ditambah ditandakan](shots/compare-files.svg)
