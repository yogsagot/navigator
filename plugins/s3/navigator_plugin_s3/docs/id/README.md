# Amazon S3

Plugin S3 membuka bucket di sebuah panel: di Amazon S3, atau di layanan apa pun yang berbicara dengan protokolnya, seperti MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi, atau DigitalOcean Spaces. Jelajahi, tampilkan dan sunting berkas, serta salin berkas masuk dan keluar dengan `F5`. Plugin ini memerlukan paket Python `boto3`, yang ikut terpasang bersama plugin.

## Membuka bucket

`Utilitas > Tautan > S3 (Amazon S3)...` (atau *S3* di bawah *Tautan* dalam daftar `Alt+F1`/`Alt+F2`) membuka pengelola tautan seperti milik protokol lainnya (halaman *Koneksi* di Bantuan), dengan baris-baris ini:

| Baris | Apa itu |
|---|---|
| *Endpoint* | Alamat layanan. Tautan baru dimulai dengan alamat Amazon, `s3.amazonaws.com`; alamat regional seperti `s3.eu-west-1.amazonaws.com` juga berfungsi. Alamat lain mana pun, seperti `minio.lan:9000`, adalah layanan tersendiri |
| *Access key* | Siapa Anda. Kosong memakai kredensial AWS yang sudah disiapkan (lingkungan, `~/.aws`, peran sebuah instans); nama profil `~/.aws` memakai profil itu; selain itu dianggap ID kunci akses, dan kunci rahasianya diminta seperti kata sandi |
| *Bucket/dir* | Bucket, dan sebuah direktori di dalamnya, tempat panel dimulai. Kosong menampilkan daftar bucket |
| *Enkripsi dengan TLS (HTTPS)* | Bila dicentang, layanan dihubungi lewat HTTPS (`s3://`); bila tidak, lewat HTTP biasa (`s3+http://`), seperti yang sering terjadi pada MinIO di mesin sebelah |

Kunci rahasia dapat disimpan di keyring desktop saat diminta; kunci itu tidak pernah ditulis di tempat lain.

Dari baris perintah: `nav s3://s3.amazonaws.com/bucket/dir`, atau `nav s3+http://KEY@minio.lan:9000/bucket`.

## Apa yang ditampilkan

Root menampilkan daftar bucket milik akun. Kunci yang tidak boleh menampilkan daftarnya tetap dapat membuka bucket berdasarkan nama. Di dalam bucket, direktori adalah prefiks objek hingga sebuah `/`.

- Berkas diunggah utuh saat disalin masuk: berkas besar naik dalam beberapa bagian sambil dibaca.
- Mengganti nama berkas menyalinnya di server dan menghapus aslinya. Direktori disalin lalu dihapus.
- Objek tidak memiliki izin, pemilik, atau tautan untuk diatur, dan waktunya adalah saat objek itu diunggah.

## Saat gagal

Endpoint yang tidak dapat dijangkau menutup koneksi, dan panel kembali ke disk. Kunci rahasia yang salah diminta lagi. Tanpa kredensial sama sekali, Navigator meminta Anda memberikan kunci akses atau menyiapkannya di `~/.aws`.
