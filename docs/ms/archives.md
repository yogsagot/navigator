# Arkib

Navigator memaparkan arkib sebagai direktori: `Enter` pada fail zip atau tar masuk ke dalamnya, dan fail di
dalamnya boleh dilihat dan disalin keluar seperti fail lain. Halaman ini tentang membuka, membuat dan mengekstrak
arkib.

## Buka arkib

![Fail zip yang dibuka dalam panel dalam paparan terperinci: direktori dan failnya dengan saiz, saiz termampat, nisbah dan tarikh, serta saiz termampat dan nisbah fail di bawah kursor](shots/open-archive.svg)

`Enter` atau `Ctrl+PgDn` pada arkib masuk ke dalamnya; `..` di bahagian atasnya keluar semula. `Enter` mengenali
arkib daripada namanya: `.zip`, `.tar.gz`, `.7z`, `.deb` dan seumpamanya. *Fail > Arkib > Buka arkib*, atau
`Ctrl+PgDn`, membuka fail di bawah kursor sebagai arkib apa pun namanya, iaitu cara untuk melihat ke dalam pustaka
statik (`.a`), atau AppImage, yang akan dijalankan oleh `Enter`. Dengan *ENTER membuka arkib* tidak ditandakan pada
halaman [Panel fail](settings.md#panel-fail) dalam tetapan, hanya `Ctrl+PgDn` yang melakukannya.

Di dalam, `F5` menyalin fail keluar. Jika format boleh diubah, `F8` memadam fail dan fail juga boleh disalin ke
dalam. Paparan terperinci menunjukkan saiz termampat setiap fail dan sejauh mana ia dimampatkan.

| Format | Apa yang diperlukan | Boleh diubah |
|---|---|---|
| ZIP, TAR, dan TAR yang dimampatkan dengan gzip, bzip2 atau xz | Tiada | Ya |
| Satu fail yang dimampatkan dengan gzip, bzip2, xz atau lzma | Tiada | Hanya satu fail itu |
| TAR atau satu fail yang dimampatkan dengan zstd | Program `zstd`, sebelum Python 3.14 | Ya; satu fail, hanya fail itu |
| 7Z | 7-Zip (`7z`, `7zz` atau `7za`) | Ya |
| RAR | `unrar`, atau `7z` atau `7zz` milik 7-Zip | Hanya dengan `rar` milik RARLAB |
| Pakej Debian dan RPM, CPIO, pustaka statik (`.a`) | Tiada | Tidak |
| Imej SquashFS dan AppImage | `unsquashfs`, daripada squashfs-tools | Tidak |

Apabila program tiada, `Enter` menyatakan yang mana satu perlu dipasang dan bukannya menjalankan fail itu. Arkib
dengan kata laluan memintanya.

## Uji arkib

*Fail > Arkib > Uji arkib*, di dalam arkib, membaca fail yang dipilih hingga habis dan menyemak setiap satu, atau
seluruh arkib apabila kursor berada pada `..` dan tiada yang ditandakan. Fail yang gagal semakannya dinamakan.
*Hanya uji* dalam kotak [Ekstrak](#ekstrak-fail) melakukan perkara yang sama dari luar.

## Cipta arkib

`Shift+F1`, atau *Fail > Arkib > Cipta arkib*, memampatkan pemilihan ke dalam arkib baharu.

![Kotak Cipta arkib: nama arkib, jenisnya, mampatan dan tiga pilihan](shots/create-archive.svg)

- *Arkibkan ke* ialah nama arkib. Baris itu dibuka pada direktori panel satu lagi; nama tanpa direktori mencipta
  arkib dalam direktori semasa. *Pepohon* memilih direktori daripada pepohon. Jika arkib itu sudah ada, anda
  ditanya sama ada hendak menambah padanya atau menggantikannya.
- *Jenis arkib* memilih format. Akhiran nama mengikut jenis, dan menaip akhiran memilih jenis. Jenis yang
  memerlukan program yang tidak anda pasang dikelabukan, dan baris di atas butang menyatakan yang mana satu.
- *Mampatan* menukar masa dengan saiz, daripada *Tiada* hingga *Ultra*. Tahap yang tiada pada sesuatu format
  dikelabukan; TAR biasa tidak mempunyainya.
- *Kata laluan* menyulitkan arkib. Ia tersedia untuk ZIP dan 7Z apabila 7-Zip dipasang, dan untuk RAR. Anda
  diminta menaipnya kali kedua.

Pilihan:

- *Simpan laluan* mengekalkan direktori setiap fail di dalam arkib, bukan namanya sahaja.
- *Alihkan fail* memadam fail selepas ia berada dalam arkib.
- *Ikuti symlink* memampatkan yang ditunjukkan pautan, bukan pautan itu sendiri.

## Ekstrak fail

![Kotak Ekstrak fail: tempat mengekstrak, Ekstrak dengan laluan ditandakan, Hanya uji, dan butang OK, Batal, Pepohon dan Bantuan](shots/extract.svg)

`Shift+F2` pada arkib, atau *Fail > Arkib > Ekstrak arkib*, membuka kandungannya ke dalam direktori yang anda
namakan. Di dalam arkib, *Ekstrak ke* mengekstrak pemilihan.

- *Ekstrak dengan laluan* mencipta direktori arkib. Tanpanya setiap fail terus masuk ke direktori sasaran.
- *Hanya uji* menyemak arkib untuk ralat dan tidak menulis apa-apa.

*Pepohon* memilih direktori sasaran daripada pepohon.
