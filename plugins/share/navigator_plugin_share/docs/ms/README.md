# Perkongsian web

Pemalam share menghantar fail ke telefon, tablet atau komputer lain pada rangkaian yang sama, tanpa kabel, awan atau
aplikasi: Navigator menawarkan fail itu pada halaman web sementara, dan peranti yang satu lagi membukanya dengan
mengimbas kod QR.

## Berkongsi

Pilih fail (dan direktori) dan pilih `Utiliti > Pemalam > Perkongsian web...`, atau *Kongsi di rangkaian...* dalam
menu klik kanan (di bawah *Pemalam*). Sebuah tetingkap terbuka dengan:

- kod QR: imbas dengan kamera telefon untuk membuka halaman itu;
- alamat, untuk ditaip ke dalam pelayar komputer lain (*Salin alamat* meletakkannya pada papan keratan);
- berapa kali sesuatu telah dimuat turun, pada tajuk dan di sebelah alamat.

Halaman itu menyenaraikan apa yang dikongsi: setiap fail untuk dimuat turun, setiap direktori sebagai zip
kandungannya, dan, jika lebih daripada satu, semuanya sebagai satu zip. Tutup tetingkap, atau tekan *Henti kongsi*,
untuk menamatkan perkongsian; ia juga tamat apabila Navigator keluar. Anda boleh terus bekerja dalam Navigator
semasa ia berkongsi.

## Perkara keselamatan yang patut diketahui

- Alamat itu mengandungi kod rawak. Peranti tanpanya – atau dengan kod yang salah – mendapat *not found* (tidak
  ditemui), dan tiada apa-apa lagi yang pernah ditawarkan: hanya apa yang anda pilih, tidak sekali-kali fail lain
  pada komputer. Pautan dalam direktori yang dikongsi yang menghala keluar daripadanya ditinggalkan daripada zipnya.
- Perkongsian hanya pada rangkaian setempat, dan bertahan hanya selagi tetingkapnya terbuka.
- Halaman itu HTTP biasa, bukan HTTPS: sesiapa pada rangkaian yang sama yang melihat alamat itu boleh mengambil
  fail tersebut. Gunakannya pada rangkaian yang anda percayai (di rumah, bukan Wi-Fi kafe).
- Tembok api pada komputer ini mungkin menghalang peranti lain: benarkan port yang ditunjukkan dalam alamat, atau
  tetapkan port tetap (di bawah) dan benarkan port itu.

## Menerima fail

Dengan `allow_upload` dihidupkan, halaman itu juga mempunyai *Send files here* (Hantar fail ke sini): fail yang
dihantar dari telefon masuk ke direktori panel, dengan nama sendiri (bernombor jika nama itu sudah digunakan),
setiap satu tidak melebihi had. Dimatikan pada mulanya.

## Tetapan

Dalam `navigator.ini`, di bawah `[plugin_share]`:

| Tetapan | Apa yang dilakukannya |
|---|---|
| `allow_upload` | Halaman menerima fail yang dihantar kepadanya (dimatikan pada mulanya) |
| `max_upload_mib` | Fail terbesar yang boleh dihantar, dalam MiB (2048) |
| `address` | Alamat untuk berkongsi; jika kosong, alamat komputer ini pada rangkaian setempat |
| `port` | Port; 0 (pada mulanya), mana-mana port yang bebas |

Kod QR memerlukan pakej Python `segno`; tanpanya tetingkap hanya menunjukkan alamat.
