# Snapshot

Pemalam snapshot menunjukkan versi terdahulu sesuatu direktori atau fail, daripada snapshot yang sudah pun disimpan
oleh sistem fail anda:

| Jenis | Dari mana datangnya |
|---|---|
| snapper | Snapshot Btrfs yang dibuat oleh snapper (openSUSE, Fedora dan lain-lain), dengan tarikh dan keterangannya |
| Timeshift | Snapshot Timeshift, dalam mod Btrfs dan dalam mod rsync (pada cakera lain juga) |
| ZFS | Snapshot sesuatu dataset ZFS |
| `.snapshot` | Snapshot yang ditawarkan oleh NetApp atau pelayan fail lain melalui NFS atau SMB |

Tiada apa-apa yang diubah: snapshot hanya dibaca, dan mendapatkan semula sesuatu ialah salinan biasa.

## Versi terdahulu

`Cakera > Pemalam > Versi terdahulu...` menyenaraikan snapshot yang mengandungi direktori panel aktif, yang terbaharu
dahulu, mengikut tarikh, jenis, nama dan keterangan. Snapshot yang diambil sebelum direktori itu wujud menyatakan
*(belum wujud ketika itu)*. Pilih satu: panel aktif pergi ke direktori itu seperti keadaannya dalam snapshot tersebut,
dan panel satu lagi ke direktori itu seperti keadaannya sekarang. Untuk memulihkan fail, salin ia ke seberang dengan
`F5`.

Apabila panel sudah berada di dalam snapshot, senarai bermula dengan *Versi semasa*, yang membawanya kembali ke
direktori seperti keadaannya sekarang.

## Banding dengan snapshot

`Cakera > Pemalam > Banding dengan snapshot...` meminta snapshot dengan cara yang sama, meletakkan panel bersebelahan,
dan membuka tetingkap *Penyegerakan*: setiap fail yang berbeza antara snapshot dengan sekarang, hingga ke dalam
kedua-dua pepohon. `F5` di situ menyalin sisi yang dipilih ke seberang, seperti dalam `Bandingkan direktori`.

## Versi sesuatu fail

*Versi fail ini*, dalam menu klik kanan sesuatu fail (di bawah *Pemalam*), menyenaraikan salinan fail itu dalam
setiap snapshot yang memilikinya, yang terbaharu dahulu. Saiz dan tarikhnya menunjukkan yang mana berbeza. `F3`
melihat satu, `F5` menyalinnya kembali, dan `..` kembali ke direktori.

## Apabila tiada apa-apa ditemui

- Direktori berada pada sistem fail tanpa snapshot (ext4, XFS tanpa snapshot LVM): tiada apa-apa untuk ditunjukkan.
- Snapshot itu milik root. Pada openSUSE, `/.snapshots` hanya boleh dibaca oleh root, dan pemalam menyatakan demikian
  dan bukannya tidak menemui apa-apa. Jalankan Navigator sebagai root, atau benarkan pengguna anda membaca snapshot,
  untuk melihatnya.
- Snapshot ZFS disenaraikan mengikut nama tanpa dilihat ke dalamnya, jadi snapshot yang diambil sebelum direktori itu
  wujud hanya diketahui apabila anda membukanya.
