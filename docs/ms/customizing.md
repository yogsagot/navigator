# Kekunci dan warna

## Kekunci pintas

*Pilihan > Konfigurasi > Kekunci pintas* menukar kekunci yang melakukan sesuatu. Kekunci disenaraikan dalam bahagian, satu
bagi setiap tempat ia berfungsi: di mana-mana, pengurus fail, editor, pemapar, kotak dialog dan seterusnya.

![Kotak Kekunci Pintas: bahagian di sebelah kiri, arahan satu bahagian dengan kekuncinya, dan butang di sebelah kanan](shots/key-bindings.svg)

Pilih arahan dan tekan kekunci yang anda mahukan untuknya.

*Simpan* menulis seluruh set ke fail, dan *Muat* membaca satu. Navigator disertakan dengan empat set: set lalainya, dan
set mengikut WordStar, DOS Navigator 1.51 dan Emacs.

Kekunci pintas disimpan dalam `keybindings.ini` di direktori konfigurasi. Kekunci yang menggerakkan kursor dalam senarai dan
dalam teks adalah tetap.

## Warna

*Pilihan > Warna* menukar warna tema yang digunakan.

![Kotak Warna: kumpulan Panel Fail dipilih, itemnya, warna depan dan belakang, atribut dan sampel teks](shots/colors.svg)

- *Kumpulan* dan *Item* memilih apa yang hendak diwarnakan.
- *Depan* dan *Belakang* memilih daripada enam belas warna; baris di sebelahnya menerima apa-apa warna, sebagai nama
  atau sebagai `#rrggbb`.
- Lima kotak itu menetapkan tebal, malap, condong, garis bawah dan terbalik. Kotak yang menunjukkan `?` membiarkan atribut itu seperti yang
  diwarisi oleh item.

Skrin mengikut apabila anda menukar sesuatu. *OK* mengekalkan perubahan untuk tema ini; *Batal* mengembalikan semuanya.

*Simpan palet* menyimpan warna sebagai tema anda sendiri, yang kemudian ditemui oleh `--theme` dan *Muat palet*. *Muat
palet* mengambil warna tema lain.

Untuk menggunakan tema lain, mulakan Navigator dengan `--theme NAME`; `--list-themes` menamakannya.
