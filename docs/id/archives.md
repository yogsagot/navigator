# Arsip

Navigator menampilkan arsip sebagai direktori: `Enter` pada berkas zip atau tar masuk ke dalamnya, dan berkas di
dalamnya dapat dilihat dan disalin keluar seperti berkas lain. Halaman ini membahas cara membuka, membuat, dan
membongkar arsip.

## Membuka arsip

![Berkas zip yang dibuka di panel dalam tampilan rinci: direktori dan berkasnya beserta ukuran, ukuran terkemas, rasio, dan tanggal, serta ukuran terkemas dan rasio berkas di bawah kursor](shots/open-archive.svg)

`Enter` atau `Ctrl+PgDn` pada arsip masuk ke dalamnya; `..` di puncaknya keluar lagi. `Enter` mengenali arsip dari
namanya: `.zip`, `.tar.gz`, `.7z`, `.deb`, dan sejenisnya. *Berkas > Arsip > Buka arsip*, atau `Ctrl+PgDn`, membuka
berkas di bawah kursor sebagai arsip apa pun namanya; dengan cara inilah Anda melihat isi pustaka statis (`.a`),
atau AppImage, yang akan dijalankan oleh `Enter`. Bila *ENTER membuka arsip* tidak dicentang di halaman [Panel
berkas](settings.md#panel-berkas) pada pengaturan, hanya `Ctrl+PgDn` yang melakukannya.

Di dalamnya, `F5` menyalin berkas keluar. Bila formatnya dapat diubah, `F8` menghapus berkas dan berkas juga dapat
disalin ke dalamnya. Tampilan rinci menunjukkan ukuran terkemas setiap berkas dan seberapa besar berkas itu
dikemas.

| Format | Yang dibutuhkan | Dapat diubah |
|---|---|---|
| ZIP, TAR, dan TAR yang dikemas dengan gzip, bzip2, atau xz | Tidak ada | Ya |
| Satu berkas yang dikemas dengan gzip, bzip2, xz, atau lzma | Tidak ada | Hanya berkas itu |
| TAR atau satu berkas yang dikemas dengan zstd | Program `zstd`, sebelum Python 3.14 | Ya; untuk satu berkas, hanya berkas itu |
| 7Z | 7-Zip (`7z`, `7zz`, atau `7za`) | Ya |
| RAR | `unrar`, atau `7z` atau `7zz` dari 7-Zip | Hanya dengan `rar` dari RARLAB |
| Paket Debian dan RPM, CPIO, pustaka statis (`.a`) | Tidak ada | Tidak |
| Image SquashFS dan AppImage | `unsquashfs`, dari squashfs-tools | Tidak |

Bila sebuah program tidak ada, `Enter` menyebutkan program mana yang perlu dipasang alih-alih menjalankan berkas.
Arsip yang memiliki kata sandi akan memintanya.

## Menguji arsip

*Berkas > Arsip > Uji arsip*, di dalam arsip, membaca seluruh berkas yang dipilih dan memeriksa masing-masing, atau
seluruh arsip bila kursor berada pada `..` dan tidak ada yang ditandai. Berkas yang gagal diperiksa disebutkan
namanya. *Hanya uji* di kotak [Ekstrak](#mengekstrak-berkas) melakukan hal yang sama dari luar.

## Membuat arsip

`Shift+F1`, atau *Berkas > Arsip > Buat arsip*, mengemas pilihan ke dalam arsip baru.

![Kotak Buat arsip: nama arsip, jenisnya, kompresi, dan tiga opsi](shots/create-archive.svg)

- *Arsipkan ke* adalah nama arsip. Baris ini dibuka dengan direktori panel lain; nama tanpa direktori membuat arsip
  di direktori saat ini. *Pohon* memilih direktori dari pohon. Bila arsip itu sudah ada, Anda ditanya apakah akan
  menambahkan ke dalamnya atau menggantinya.
- *Jenis arsip* memilih format. Akhiran nama mengikuti jenisnya, dan mengetik akhiran memilih jenisnya. Jenis yang
  membutuhkan program yang tidak terpasang tampil kelabu, dan baris di atas tombol-tombol menyebutkan program mana.
- *Kompresi* menukar waktu dengan ukuran, dari *Tidak ada* sampai *Ultra*. Tingkat yang tidak dimiliki suatu format
  tampil kelabu; TAR biasa tidak memiliki tingkat sama sekali.
- *Kata sandi* mengenkripsi arsip. Opsi ini tersedia untuk ZIP dan 7Z bila 7-Zip terpasang, dan untuk RAR. Anda
  diminta mengetiknya untuk kedua kalinya.

Opsi:

- *Simpan jalur* menyimpan direktori setiap berkas di dalam arsip, bukan hanya namanya.
- *Pindahkan berkas* menghapus berkas setelah berkas itu masuk ke arsip.
- *Ikuti symlink* mengemas apa yang ditunjuk oleh tautan, bukan tautannya sendiri.

## Mengekstrak berkas

![Kotak Ekstrak berkas: tujuan ekstraksi, Ekstrak dengan jalur dicentang, Hanya uji, serta tombol OK, Batal, Pohon, dan Bantuan](shots/extract.svg)

`Shift+F2` pada arsip, atau *Berkas > Arsip > Ekstrak arsip*, membongkarnya ke direktori yang Anda sebutkan. Di
dalam arsip, *Ekstrak ke* membongkar pilihan.

- *Ekstrak dengan jalur* membuat direktori-direktori arsip. Tanpa opsi ini setiap berkas langsung masuk ke
  direktori tujuan.
- *Hanya uji* memeriksa arsip terhadap galat dan tidak menulis apa pun.

*Pohon* memilih direktori tujuan dari pohon.
