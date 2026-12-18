# Alat PDF

Alat PDF bekerja pada berkas PDF yang dipilih di panel: berkas bertanda, atau berkas di bawah kursor. Alat ini ada di
`Utilitas > Plugin > Pengolah PDF`; *Putar halaman* dan *Ambil halaman* juga ada di menu klik kanan sebuah PDF (di
bawah *Plugin*).

Setiap berkas baru diletakkan di samping berkas asli, di direktori yang sama, dan berkas yang sudah ada tidak pernah
ditimpa: nama yang sudah dipakai diberi nomor, seperti `merged (2).pdf`. Satu-satunya pengecualian adalah
*Putar halaman* dengan *Ganti berkas asli*. Berkas ditulis utuh atau tidak sama sekali, dan operasi yang lama
menampilkan kemajuannya serta dapat dihentikan.

## Gabungkan

`Gabungkan...` menaruh halaman-halaman PDF yang dipilih (dua atau lebih) satu demi satu ke dalam berkas baru. Kotaknya
mendaftar PDF tersebut dalam urutan halamannya akan disusun: pindahkan satu dengan *Ke atas* dan *Ke bawah*, lalu beri
nama berkas baru (`merged.pdf` pada awalnya).

## Pecah per halaman

Setiap halaman dari tiap PDF yang dipilih menjadi berkas tersendiri: `report.pdf` menghasilkan `report-001.pdf`,
`report-002.pdf` dan seterusnya.

## Ambil halaman

Menanyakan halaman mana, lalu menulisnya, sesuai urutan yang ditulis, ke dalam berkas baru yang dinamai menurut halaman
itu: `report-p1-3,5.pdf`. Halaman ditulis seperti di dialog cetak: `1-3, 5, 8-` berarti halaman 1 sampai 3, halaman 5,
dan halaman 8 sampai akhir; `3,1` menaruh halaman 3 sebelum halaman 1.

## Putar halaman

Menanyakan halaman mana (semua pada awalnya) dan ke arah mana: 90 derajat searah jarum jam, 180 derajat, atau 90
derajat berlawanan jarum jam. Hasilnya masuk ke `report-rotated.pdf`, atau, dengan *Ganti berkas asli*, menimpa berkas
itu sendiri.

## Enkripsi dan dekripsi

`Enkripsi...` meminta kata sandi dua kali dan menulis `report-encrypted.pdf`, yang meminta kata sandi itu saat dibuka.
Fitur ini memakai AES-256 bila paket Python `cryptography` terpasang; tanpanya, RC4 yang lebih lemah dipakai dan Anda
diberi tahu tentang hal itu.

`Dekripsi...` meminta kata sandi PDF terenkripsi yang dipilih dan menulis `report-decrypted.pdf` tanpa kata sandi.

PDF yang memerlukan kata sandi tidak dapat digabungkan, dipecah, diambil halamannya, atau diputar: dekripsi dulu.
