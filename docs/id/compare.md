# Membandingkan

## Membandingkan direktori

*Panel > Bandingkan direktori* membandingkan berkas kedua panel menurut nama.

![Kotak Bandingkan direktori: apa yang dibandingkan, dan apa yang dilakukan terhadap berkas yang berbeda](shots/compare-directories.svg)

- *Bandingkan ukuran*, *Bandingkan waktu*, *Bandingkan atribut*, dan *Bandingkan isi* memilih apa yang membuat dua
  berkas bernama sama dianggap sama. Hanya *Bandingkan isi* yang membaca berkas, dan memakan waktu lebih lama.
- *Pilih* menandai, di setiap panel, berkas yang tidak memiliki padanan di panel lain. Menyalin berkas bertanda ke
  seberang membuat direktori lain itu mutakhir.
- *Batal pilih* sebaliknya menghapus tanda dari berkas-berkas itu.
- *Jendela, rekursif* membandingkan direktori beserta seluruh isinya, dan membuka jendela Sinkronisasi.

## Sinkronisasi

Jendela Sinkronisasi mendaftar setiap berkas yang hanya ada di satu sisi atau berbeda, dengan direktori panel kiri
di sebelah kiri. Setiap baris memiliki tindakan: salin ke kanan, salin ke kiri, hapus, atau lewati. Jendela ini
mengusulkan satu tindakan, dan menu *Sinkronisasi* mengubahnya untuk baris di bawah kursor atau untuk semua baris
sekaligus.

![Jendela Sinkronisasi: tiga berkas yang berbeda, masing-masing dengan arah penyalinannya, serta ukuran dan tanggal di kedua sisi](shots/synchronize.svg)

- *Sinkronkan*, `F5`, menjalankan tindakan-tindakan itu, setelah bertanya dulu.
- *Bandingkan berkas*, `Enter` atau `F3`, menampilkan kedua berkas pada baris itu berdampingan.
- *Bandingkan lagi*, `Ctrl+R`, membaca ulang kedua direktori.
- *Tampilkan hanya kiri*, *Tampilkan hanya kanan*, *Tampilkan berbeda*, dan *Tampilkan identik* memilih baris mana
  yang didaftar.
- *Tampilan pohon*, `Ctrl+T`, mendaftar baris-baris sebagai pohon direktori.
- *Opsi* mengatur cara berkas dibandingkan, dan [masker berkas](panels.md#masker-berkas) untuk berkas mana yang
  diperhatikan.

### Opsi

*Opsi* di jendela Sinkronisasi mengatur apa yang dibandingkan dan bagaimana. *OK* membandingkan ulang kedua
direktori.

- *Mask berkas* memilih berkas yang diperhatikan; bila kosong, semuanya dibandingkan. Pola dipisahkan dengan `;`.
  Tanda `-` sebelum pola mengecualikan berkasnya, dan `/` sesudah pola menunjuk direktori: `*.py;-.git/`.
- *Waktu dianggap sama* menyatakan seberapa dekat dua waktu harus sama: *Tepat, sampai detik*, *Dalam 2 detik
  (FAT)*, atau *Dalam semenit (FTP)*.
- *Atau tepat sejam berbeda* juga menganggap sama waktu yang berselisih satu jam, yang terjadi pada disk FAT akibat
  pergantian waktu musim panas.
- *Asimetris: kanan menjadi salinan kiri* mengusulkan penghapusan apa yang hanya ada di sisi kanan, dan penyalinan
  setiap berkas yang berbeda ke kanan, mana pun yang lebih baru.

## Membandingkan berkas

*Berkas > Bandingkan berkas* menampilkan dua berkas berdampingan dengan perbedaannya ditandai. Perintah ini
mengambil dua berkas bertanda di panel aktif. Bila tidak ada yang ditandai, perintah ini mengambil berkas di bawah
kursor dan berkas bernama sama di panel lain, atau, bila tidak ada yang bernama sama, berkas di bawah kursor panel
lain.

![Dua versi sebuah berkas berdampingan, dengan baris yang diubah dan ditambahkan ditandai](shots/compare-files.svg)
