# Snapshot

Plugin snapshot menampilkan versi lama sebuah direktori atau berkas, dari snapshot yang sudah disimpan oleh sistem
berkas Anda:

| Jenis | Asalnya |
|---|---|
| snapper | Snapshot Btrfs yang dibuat oleh snapper (openSUSE, Fedora, dan lainnya), dengan tanggal dan deskripsinya |
| Timeshift | Snapshot Timeshift, dalam mode Btrfs dan mode rsync (juga di disk lain) |
| ZFS | Snapshot sebuah dataset ZFS |
| `.snapshot` | Snapshot yang ditawarkan NetApp atau server berkas lain melalui NFS atau SMB |

Tidak ada yang diubah: snapshot hanya dibaca, dan mengambil kembali sesuatu adalah salinan biasa.

## Versi sebelumnya

`Disk > Plugin > Versi sebelumnya...` mendaftar snapshot yang memuat direktori panel aktif, yang terbaru lebih dulu,
dengan tanggal, jenis, nama, dan deskripsi. Snapshot yang diambil sebelum direktori itu ada bertuliskan
*(belum ada saat itu)*. Pilih satu: panel aktif berpindah ke direktori seperti keadaannya dalam snapshot itu, dan panel
lain ke direktori seperti keadaannya sekarang. Untuk memulihkan sebuah berkas, salin berkas itu ke sisi lain dengan
`F5`.

Jika panel sudah berada di dalam sebuah snapshot, daftar diawali dengan *Versi saat ini*, yang membawanya kembali ke
direktori seperti keadaannya sekarang.

## Bandingkan dengan snapshot

`Disk > Plugin > Bandingkan dengan snapshot...` meminta snapshot dengan cara yang sama, menempatkan panel
berdampingan, dan membuka jendela *Sinkronisasi*: setiap berkas yang berbeda antara snapshot dan keadaan sekarang,
menelusuri kedua pohon. `F5` di jendela itu menyalin sisi yang dipilih ke sisi lain, seperti di
`Bandingkan direktori`.

## Versi sebuah berkas

*Versi berkas ini*, di menu klik kanan sebuah berkas (di bawah *Plugin*), mendaftar salinan berkas itu di setiap
snapshot yang memilikinya, yang terbaru lebih dulu. Ukuran dan tanggalnya menunjukkan mana yang berbeda. `F3`
menampilkan satu, `F5` menyalinnya kembali, dan `..` kembali ke direktori.

## Jika tidak ada yang ditemukan

- Direktori berada di sistem berkas tanpa snapshot (ext4, XFS tanpa snapshot LVM): tidak ada yang bisa ditampilkan.
- Snapshot dimiliki root. Di openSUSE, `/.snapshots` hanya bisa dibaca oleh root, dan plugin mengatakan hal itu
  alih-alih tidak menemukan apa pun. Jalankan Navigator sebagai root, atau izinkan pengguna Anda membaca snapshot,
  untuk melihatnya.
- Snapshot ZFS didaftar menurut nama tanpa dilihat isinya, sehingga snapshot yang diambil sebelum direktori itu ada
  baru ketahuan saat Anda membukanya.
