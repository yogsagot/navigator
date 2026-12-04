# Sambungan

Cara panel diletakkan pada pelayan, dan cara sambungan yang anda gunakan disimpan. Apa itu setiap jenis tempat, dan
cara lain untuk sampai ke sana, ada dalam [Tempat selain cakera](drives.md).

## Pengurus pautan

Setiap item *Utiliti > Pautan*, seperti *SSH (SFTP)* (`Alt+F11`), membuka sambungan yang disimpan untuk protokol
itu di sebelah kiri dan baris satu sambungan di sebelah kanan.

![Kotak pautan SSH: tiga sambungan tersimpan di sebelah kiri, nama, host, login, port dan direktori yang pertama di sebelah kanan](shots/link-manager.svg)

- Kotak dibuka dengan baris kosong. Isikannya dan tekan *Sambungkan* untuk sambungan yang tidak disimpan.
- Pilih sambungan di bawah *Tersimpan* untuk meletakkannya dalam baris. Klik dua kali menyambung kepadanya.
- *Baharu* membuat sambungan yang disimpan, dengan nama yang boleh anda taip ganti. *Simpan* menyimpan apa yang
  anda ubah; sambungan yang diubah ditandakan `*`, dan meninggalkannya akan bertanya sama ada hendak menyimpan.
  *Padam* membuang sambungan.
- *Sambungkan* menghantar panel aktif ke sana. Daripada *Utiliti > Shell jauh* ia membuka shell dalam tetingkap
  sebagai ganti.

Baris itu ialah baris [sambungan](#satu-sambungan). Setiap satu mengingati apa yang dipegangnya sebelum ini; `Down`
pada baris membuka sejarahnya.

Pengurus SSH mempunyai tiga lagi:

- *Pilihan ssh* diberikan kepada `ssh` apabila shell jauh dibuka.
- *Penerusan* menetapkan [penerusan port](#penerusan-port) sambungan itu.
- *Salin kunci* meletakkan salah satu kunci awam anda pada pelayan, supaya sambungan berikutnya tidak memerlukan
  kata laluan.

*Konfigurasi* pengurus rclone menjalankan `rclone config` untuk menyediakan remote.

## Satu sambungan

![Kotak pautan SSH yang telah diisi: host, login, port, direktori dan nama, dan Simpan di senarai Pautan](shots/connect.svg)

| Baris | Maksudnya |
|---|---|
| *Host* | Nama atau alamat pelayan. Untuk SSH, nama `Host` daripada `~/.ssh/config` boleh digunakan, dan apa yang dinyatakan fail itu mengisi login dan port yang dibiarkan kosong |
| *Login* | Pengguna untuk menyambung |
| *Port* | Port, apabila ia bukan port lazim protokol itu |
| *Direktori* | Tempat panel bermula pada pelayan |
| *Nama* | Nama sambungan itu disimpan |

Baris berbeza sedikit antara protokol: sambungan FTP mempunyai *Sulitkan dengan TLS*, yang menjadikannya FTPS, dan
tempat GVfs/KIO hanya mempunyai *Nama* dan *URI*.

*Simpan di senarai Pautan* menyimpan sambungan dengan namanya, untuk disambung semula dalam satu langkah.

## Kata laluan dan frasa laluan

Kata laluan pelayan, atau frasa laluan kunci persendirian, diminta apabila sambungan memerlukannya. *Simpan di
keyring* mengingatinya dalam keyring desktop, supaya ia tidak diminta lagi. Ia hanya dipaparkan di tempat yang
ada keyring untuk menyimpannya.

## Kunci host yang tidak dikenali

Kali pertama anda menyambung ke pelayan SSH, kunci hostnya tiada dalam `~/.ssh/known_hosts`, dan anda ditanya sama
ada hendak diteruskan, seperti yang ditanya oleh `ssh`.

![Soalan Host SSH tidak dikenali: host, jenis kunci dan cap jarinya, serta butang Terima, Simpan dan Batal](shots/host-key.svg)

- *Terima* mempercayai kunci itu untuk sambungan ini sahaja.
- *Simpan* juga menulisnya ke `~/.ssh/known_hosts`, supaya anda tidak ditanya lagi.
- *Batal* tidak menyambung.

Bandingkan cap jari yang dipaparkan dengan yang anda terima daripada pentadbir pelayan sebelum menerima.

## Penerusan port

*Penerusan* dalam pengurus SSH menyenaraikan penerusan port bagi sesuatu sambungan. *Tambah*, *Sunting* dan *Padam*
mengubah senarai itu, yang disimpan bersama sambungan apabila anda menyimpannya.

![Kotak Penerusan port: dua penerusan setempat, satu jauh dan satu SOCKS dinamik, dengan Tambah, Sunting dan Padam](shots/port-forwards.svg)

| Jenis | Apa yang dilakukannya |
|---|---|
| *Setempat (-L)* | Port pada mesin ini menuju ke destinasi, yang dicapai dari pelayan |
| *Jauh (-R)* | Port pada pelayan menuju ke destinasi, yang dicapai dari mesin ini |
| *Dinamik, SOCKS (-D)* | Port pada mesin ini ialah proksi SOCKS melalui pelayan |

*Alamat dengar* dan *Port dengar* ialah hujung yang menunggu sambungan, dan *Host destinasi* serta *Port
destinasi* ialah tempat ia dihantar. Penerusan dinamik tiada destinasi.

## Pautan tersimpan

*Utiliti > Pautan tersimpan* menyenaraikan sambungan yang disimpan bagi setiap protokol dalam satu kotak.
*Sambungkan* membuka yang di bawah kursor, *Sunting* mengubahnya, *Tambah* membuat yang baharu dan *Padam*
membuangnya. Perubahan disimpan apabila anda keluar dengan *OK*.

![Kotak Pautan tersimpan: lima sambungan melalui SFTP, FTP, SMB dan S3, setiap satu dengan nama, protokol dan pelayannya](shots/saved-links.svg)

*Utiliti > Putuskan*, `Alt+H`, menutup sambungan; panel yang memaparkannya kembali ke cakera.
