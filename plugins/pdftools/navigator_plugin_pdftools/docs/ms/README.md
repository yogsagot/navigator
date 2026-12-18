# Alat PDF

Alat PDF bekerja pada fail PDF yang dipilih dalam panel: fail bertanda, atau fail di bawah kursor. Ia terdapat di bawah
`Utiliti > Pemalam > Alat PDF`; *Putar halaman* dan *Ekstrak halaman* juga terdapat dalam menu klik kanan sesuatu PDF
(di bawah *Pemalam*).

Setiap fail baharu diletakkan di sebelah fail asal, dalam direktori yang sama, dan fail sedia ada tidak pernah ditulis
ganti: nama yang sudah digunakan diberi nombor, seperti `merged (2).pdf`. Satu-satunya pengecualian ialah
*Putar halaman* dengan *Ganti yang asal*. Fail ditulis sepenuhnya atau tidak langsung, dan operasi yang panjang
memaparkan kemajuannya dan boleh dihentikan.

## Gabung

`Gabung...` meletakkan halaman PDF yang dipilih (dua atau lebih) satu demi satu dalam fail baharu. Kotak itu
menyenaraikannya mengikut susunan halamannya akan diikuti: alihkan satu dengan *Alih ke atas* dan *Alih ke bawah*, dan
beri fail baharu itu nama (`merged.pdf` pada mulanya).

## Pisah kepada halaman

Setiap halaman bagi setiap PDF yang dipilih menjadi fail tersendiri: `report.pdf` menghasilkan `report-001.pdf`,
`report-002.pdf` dan seterusnya.

## Ekstrak halaman

Bertanya halaman mana, kemudian menulisnya, mengikut susunan yang ditulis, ke dalam fail baharu yang dinamakan sempena
halaman itu: `report-p1-3,5.pdf`. Halaman ditulis seperti dalam kotak dialog cetak: `1-3, 5, 8-` ialah halaman 1
hingga 3, halaman 5, dan halaman 8 hingga akhir; `3,1` meletakkan halaman 3 sebelum halaman 1.

## Putar halaman

Bertanya halaman mana (semua pada mulanya) dan ke arah mana: 90 darjah ikut arah jam, 180 darjah, atau 90 darjah lawan
arah jam. Hasilnya masuk ke `report-rotated.pdf`, atau, dengan *Ganti yang asal*, menimpa fail itu sendiri.

## Sulitkan dan nyahsulit

`Sulitkan...` meminta kata laluan dua kali dan menulis `report-encrypted.pdf`, yang meminta kata laluan itu apabila
dibuka. Ia menggunakan AES-256 apabila pakej Python `cryptography` dipasang; tanpanya, RC4 yang lebih lemah digunakan
dan anda diberitahu tentangnya.

`Nyahsulit...` meminta kata laluan PDF bersulit yang dipilih dan menulis `report-decrypted.pdf` tanpa kata laluan.

PDF yang memerlukan kata laluan tidak boleh digabung, dipisah, diekstrak halamannya atau diputar: nyahsulitkannya
dahulu.
