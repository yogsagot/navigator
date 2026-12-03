# Koneksi

Cara menaruh panel di server, dan cara koneksi yang Anda gunakan disimpan. Apa itu setiap jenis tempat, dan cara
lain untuk menjangkaunya, ada di [Tempat selain disk](drives.md).

## Pengelola tautan

Setiap butir *Utilitas > Tautan*, seperti *SSH (SFTP)* (`Alt+F11`), membuka koneksi yang disimpan untuk protokol
itu di sebelah kiri dan baris-baris satu koneksi di sebelah kanan.

![Kotak tautan SSH: tiga koneksi tersimpan di kiri, serta nama, host, login, port, dan direktori yang pertama di kanan](shots/link-manager.svg)

- Kotak ini dibuka dengan baris-baris kosong. Isilah lalu tekan *Sambungkan* untuk koneksi yang tidak disimpan.
- Pilih koneksi di bawah *Tersimpan* untuk memasukkannya ke baris-baris. Klik ganda menyambung ke koneksi itu.
- *Baru* membuat koneksi tersimpan, dengan nama yang dapat Anda timpa. *Simpan* menyimpan apa yang Anda ubah;
  koneksi yang diubah ditandai `*`, dan meninggalkannya akan menanyakan apakah perlu disimpan. *Hapus* menghapus
  koneksi.
- *Sambungkan* mengirim panel aktif ke sana. Dari *Utilitas > Shell jarak jauh*, tombol ini malah membuka shell di
  sebuah jendela.

Baris-barisnya adalah baris [sebuah koneksi](#sebuah-koneksi). Setiap baris mengingat apa yang pernah dimuatnya;
`Down` pada sebuah baris membuka riwayatnya.

Pengelola SSH memiliki tiga lagi:

- *Opsi ssh* diteruskan ke `ssh` saat shell jarak jauh dibuka.
- *Penerusan* mengatur [penerusan port](#penerusan-port) koneksi itu.
- *Salin kunci* menaruh salah satu kunci publik Anda di server, sehingga koneksi berikutnya tidak memerlukan kata
  sandi.

*Konfigurasi* pada pengelola rclone menjalankan `rclone config` untuk menyiapkan remote.

## Sebuah koneksi

![Kotak tautan SSH yang terisi: host, login, port, direktori, dan nama, serta Simpan di daftar Tautan](shots/connect.svg)

| Baris | Artinya |
|---|---|
| *Host* | Nama atau alamat server. Untuk SSH, nama `Host` dari `~/.ssh/config` dapat dipakai, dan isi berkas itu mengisi login dan port yang dibiarkan kosong |
| *Login* | Pengguna yang dipakai untuk tersambung |
| *Port* | Port, bila bukan port yang biasa untuk protokol itu |
| *Direktori* | Tempat panel dimulai di server |
| *Nama* | Nama yang dipakai untuk menyimpan koneksi |

Baris-barisnya sedikit berbeda antarprotokol: koneksi FTP memiliki *Enkripsi dengan TLS*, yang menjadikannya FTPS,
dan tempat GVfs/KIO hanya memiliki *Nama* dan *URI*.

*Simpan di daftar Tautan* menyimpan koneksi dengan namanya, untuk tersambung lagi dalam satu langkah.

## Kata sandi dan frasa sandi

Kata sandi server, atau frasa sandi kunci privat, diminta bila koneksi memerlukannya. *Simpan di keyring*
mengingatnya di keyring desktop, sehingga tidak diminta lagi. Opsi ini hanya ditampilkan bila ada keyring untuk
menyimpannya.

## Kunci host yang tidak dikenal

Pertama kali Anda tersambung ke server SSH, kunci host-nya belum ada di `~/.ssh/known_hosts`, dan Anda ditanya
apakah akan melanjutkan, seperti yang ditanyakan `ssh`.

![Pertanyaan Host SSH tak dikenal: host, jenis kunci dan sidik jarinya, serta tombol Terima, Simpan, dan Batal](shots/host-key.svg)

- *Terima* memercayai kunci itu hanya untuk koneksi ini.
- *Simpan* juga menuliskannya ke `~/.ssh/known_hosts`, sehingga Anda tidak ditanya lagi.
- *Batal* tidak menyambung.

Sebelum menerima, bandingkan sidik jari yang ditampilkan dengan sidik jari yang Anda peroleh dari administrator
server.

## Penerusan port

*Penerusan* di pengelola SSH mendaftar penerusan port sebuah koneksi. *Tambah*, *Edit*, dan *Hapus* mengubah daftar
itu, yang disimpan bersama koneksi saat Anda menyimpannya.

![Kotak Penerusan port: dua penerusan lokal, satu jarak jauh, dan satu SOCKS dinamis, dengan Tambah, Edit, dan Hapus](shots/port-forwards.svg)

| Jenis | Fungsinya |
|---|---|
| *Lokal (-L)* | Sebuah port di mesin ini mengarah ke tujuan, yang dijangkau dari server |
| *Jarak jauh (-R)* | Sebuah port di server mengarah ke tujuan, yang dijangkau dari mesin ini |
| *Dinamis, SOCKS (-D)* | Sebuah port di mesin ini menjadi proksi SOCKS melalui server |

*Alamat dengar* dan *Port dengar* adalah ujung yang menunggu koneksi, sedangkan *Host tujuan* dan *Port tujuan*
adalah ke mana koneksi itu dikirim. Penerusan dinamis tidak memiliki tujuan.

## Tautan tersimpan

*Utilitas > Tautan tersimpan* mendaftar koneksi tersimpan dari setiap protokol dalam satu kotak. *Sambungkan*
membuka koneksi di bawah kursor, *Edit* mengubahnya, *Tambah* membuat yang baru, dan *Hapus* menghapusnya.
Perubahan disimpan saat Anda keluar dengan *OK*.

![Kotak Tautan tersimpan: lima koneksi melalui SFTP, FTP, SMB, dan S3, masing-masing dengan nama, protokol, dan servernya](shots/saved-links.svg)

*Utilitas > Putuskan*, `Alt+H`, menutup sebuah koneksi; panel yang sedang menampilkannya kembali ke disk.
