# Amazon S3

Pemalam S3 membuka bucket dalam panel: pada Amazon S3, atau pada mana-mana perkhidmatan yang menggunakan protokolnya, seperti MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi atau DigitalOcean Spaces. Semak imbas bucket itu, papar dan sunting fail, dan salin fail masuk dan keluar dengan `F5`. Ia memerlukan pakej Python `boto3`, yang dibawa bersama apabila pemalam dipasang.

## Membuka bucket

`Utiliti > Pautan > S3 (Amazon S3)...` (atau *S3* di bawah *Pautan* dalam senarai `Alt+F1`/`Alt+F2`) membuka pengurus pautan seperti protokol yang lain (halaman bantuan *Sambungan*), dengan baris berikut:

| Baris | Apakah ia |
|---|---|
| *Endpoint* | Alamat perkhidmatan. Pautan baharu bermula dengan alamat Amazon, `s3.amazonaws.com`; alamat serantau seperti `s3.eu-west-1.amazonaws.com` juga berfungsi. Mana-mana alamat lain, seperti `minio.lan:9000`, ialah perkhidmatan tersendiri |
| *Access key* | Siapa anda. Kosong menggunakan kelayakan AWS yang sudah disediakan (persekitaran, `~/.aws`, peranan instans); nama profil `~/.aws` menggunakan profil itu; selain itu ialah ID access key, dan kunci rahsianya diminta seperti kata laluan |
| *Bucket/dir* | Bucket, dan direktori di dalamnya, tempat panel bermula. Kosong menyenaraikan bucket |
| *Sulitkan dengan TLS (HTTPS)* | Jika ditanda, perkhidmatan dicapai melalui HTTPS (`s3://`); jika tidak ditanda, melalui HTTP biasa (`s3+http://`), seperti yang sering berlaku pada MinIO di mesin sebelah |

Kunci rahsia boleh disimpan dalam keyring desktop apabila ia diminta; ia tidak pernah ditulis di tempat lain.

Dari baris arahan: `nav s3://s3.amazonaws.com/bucket/dir` atau `nav s3+http://KEY@minio.lan:9000/bucket`.

## Apa yang dipaparkan

Akar menyenaraikan bucket akaun. Kunci yang tidak dibenarkan menyenaraikannya masih boleh membuka bucket mengikut nama. Di dalam bucket, direktori ialah awalan objek sehingga `/`.

- Fail dimuat naik sepenuhnya apabila disalin masuk: fail yang besar dihantar dalam bahagian semasa ia dibaca.
- Menamakan semula fail menyalinnya pada pelayan dan memadam yang asal. Direktori disalin dan kemudian dipadam.
- Objek tidak mempunyai kebenaran, pemilik atau pautan untuk ditetapkan, dan masanya ialah masa ia dimuat naik.

## Apabila gagal

Endpoint yang tidak dapat dicapai menutup sambungan, dan panel kembali ke cakera. Kunci rahsia yang salah diminta semula. Tanpa sebarang kelayakan, Navigator meminta anda memberikan access key atau menyediakannya dalam `~/.aws`.
