# Panel

Pengelola berkas menampilkan dua panel berdampingan, masing-masing mendaftar berkas dari satu direktori. Salah
satunya aktif: panel itu memiliki bilah kursor, dan perintah bekerja pada berkasnya dan biasanya menawarkan
direktori panel lain sebagai tempat untuk menaruh hasilnya.

![Sebuah panel: direktori lebih dulu, lalu berkas dengan ukurannya, dan tiga baris tentang berkas di bawah kursor](shots/panel.svg)

## Berpindah-pindah

| Tombol | Fungsinya |
|---|---|
| `Tab` | Beralih ke panel lain |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Memindahkan kursor |
| `Enter` | Masuk ke direktori atau arsip, menjalankan program, atau membuka berkas |
| `Backspace`, `Ctrl+PgUp` | Pergi ke direktori induk |
| `Ctrl+\` | Pergi ke direktori akar |
| `Ctrl+R` | Membaca ulang direktori |
| `Alt+Backspace` | Mendaftar direktori yang pernah Anda kunjungi |
| `Alt+=` | Menampilkan direktori yang sama di panel lain |
| `Ctrl+U` | Menukar kedua panel |

Mengetikkan huruf akan menulis di baris perintah di bawah panel; lihat [baris perintah](console.md).

Panel membaca ulang direktorinya dengan sendirinya ketika ada yang berubah di dalamnya.

## Tampilan

`Ctrl+Y` berganti-ganti di antara tiga tampilan panel:

![Panel dalam tampilan rinci: nama, ukuran, atribut dan tanggal setiap berkas dalam kolom](shots/panel-detailed.svg)

- *Sederhana*: nama dan ukuran.
- *Rinci*: nama dengan ukuran, atribut, pemilik dan tanggal dalam kolom. `Alt+K` memilih kolomnya.
- *Daftar*: nama saja, dalam beberapa kolom.

Dalam tampilan sederhana dan rinci, `Left` dan `Right` menggulir nama yang panjang. Dalam tampilan rinci, klik
pada judul kolom mengurutkan menurut kolom itu, dan klik kedua membalik urutannya.

`Ctrl+H` menampilkan atau menyembunyikan berkas tersembunyi, dan `Alt+I` menampilkan atau menyembunyikan baris di
bawah daftar.

## Pengurutan

`Alt+B` memilih urutan panel: menurut nama, ekstensi, ukuran, waktu, atribut, pemilik atau jenis, masing-masing ke
salah satu arah, atau tanpa urutan. Direktori didaftar sebelum berkas.

## Menandai berkas

Perintah bekerja pada berkas bertanda, atau pada berkas di bawah kursor jika tidak ada yang ditandai.

| Tombol | Fungsinya |
|---|---|
| `Ins`, atau `Space` saat baris perintah kosong | Menandai berkas atau menghapus tandanya, lalu turun |
| `Gray +` | Menandai berkas yang cocok dengan masker |
| `Gray -` | Menghapus tanda berkas yang cocok dengan masker |
| `Gray *` | Membalik tanda |
| `Ctrl+A` | Menandai semuanya |

Dengan tetikus, tombol tengah menandai berkas, dan menyeret dengannya menandai setiap berkas yang dilewati. `Shift`
atau `Ctrl` dengan klik kiri menandai dari kursor sampai berkas yang diklik.

Baris di bawah daftar menyebutkan berapa berkas yang ditandai dan ukuran totalnya.

## Pencarian cepat

`Ctrl+S` memulai pencarian menurut nama: ketikkan huruf-huruf pertama dan kursor pergi ke nama pertama yang
diawali huruf-huruf itu. `Ctrl+S` sekali lagi pergi ke nama berikutnya. `Esc` mengakhiri pencarian; tombol lain
mana pun mengakhirinya dan melakukan fungsinya yang biasa, sehingga `Enter` langsung masuk ke direktori yang
ditemukan.

## Menyalin melalui papan klip

`Ctrl+C` menyalin pilihan dan `Ctrl+X` memotongnya; `Ctrl+V` di direktori lain menempelkan berkas-berkas itu di
sana, dengan bertanya seperti [Salin dan pindah](file-operations.md#menyalin-dan-memindahkan). `Esc` melupakan berkas-berkas
itu. Tombol-tombol ini bekerja pada panel selama baris perintah kosong.

## Sisi yang lain

Sisi yang tidak aktif dapat menampilkan hal lain di tempat panel:

| Tombol | Yang ditampilkannya |
|---|---|
| `Ctrl+T` | Pohon direktori |
| `Ctrl+Q` | Tampilan cepat berkas di bawah kursor |
| `Ctrl+L` | [Informasi](#panel-informasi) tentang direktori, disk, dan berkas di bawah kursor |

Tombol yang sama mengembalikan panelnya. `Ctrl+F1` dan `Ctrl+F2` menyembunyikan sisi kiri dan kanan, `Ctrl+P`
menyembunyikan sisi yang tidak aktif, dan `Alt+Left` serta `Alt+Right` menggeser pembatas di antara kedua sisi.

`Alt+F12` beralih ke kolom Miller: sederet kolom sempit, satu untuk setiap direktori di sepanjang jalur, dengan
pratinjau dari apa yang ada di bawah kursor.

![Kolom Miller: direktori src, direktori navkit di dalamnya dengan widget.py di bawah kursor, dan awal teks widget.py](shots/miller.svg)

## Panel informasi

`Ctrl+L` menaruh informasi tentang panel aktif di tempat panel lain, dan `Ctrl+L` sekali lagi mengembalikan
panelnya. Panel informasi mengikuti panel aktif saat Anda berpindah:

![Panel informasi: direktori dan totalnya, berkas di bawah kursor dengan jenis, ukuran, waktu, atribut, pemilik dan tautannya, ukuran disk, ruang kosong dan labelnya, serta memori](shots/info-panel.svg)

- nama direktori, serta berapa banyak berkas di dalamnya dan ukurannya;
- berkas di bawah kursor: jenis, ukuran, waktu, atribut, pemilik, jumlah tautan dan inode-nya. Gambar, suara,
  video, PDF dan program mendapat lebih banyak: ukurannya dalam piksel, durasi, aliran, halaman, atau pustaka yang
  diperlukan program. Yang didapat suara atau video memerlukan `ffprobe` dari FFmpeg;
- sistem berkas tempat direktori berada: ukurannya, ruang kosong, dan perangkat atau labelnya. Di server, servernya
  dan cara koneksi dibuat; di dalam arsip, arsipnya;
- memori komputer, berapa yang masih boleh dipakai program, dan berapa yang dipakai Navigator sendiri;
- berkas informasi direktori, `DirInfo` atau `File_ID.DIZ`, jika ada.

Jika isinya lebih banyak dari yang muat, `Tab` memindahkan papan ketik ke dalamnya untuk menggulirnya dengan
tombol panah, `PgUp` dan `PgDn`; roda tetikus juga menggulirnya. Halaman [Panel info](settings.md#panel-info) di
pengaturan memilih baris mana yang ditampilkan.

## Lebih dari satu pengelola berkas

`Ctrl+F3` membuka jendela pengelola berkas lain. Lihat [Jendela](windows.md) untuk berpindah antarjendela.

## Masker berkas

Beberapa kotak menerima masker berkas. Masker adalah satu pola atau lebih yang dipisahkan dengan `;`, dengan `*`
mewakili teks apa saja dan `?` mewakili satu karakter apa saja. Pola yang diawali `-` mengecualikan apa yang
cocok dengannya, dan pola terakhir yang cocok dengan sebuah nama yang menentukan: `*;-*.bak` adalah setiap berkas
kecuali cadangan.

## Opsi panel

`Alt+S`, atau *Panel > Atur Panel*, mengatur cara panel aktif mendaftar berkasnya. Pilihan yang sama untuk setiap
panel baru ada di halaman *Bawaan panel* di [pengaturan](settings.md#bawaan-panel).

- *Urut menurut* memilih urutan: menurut nama, ekstensi, ukuran, waktu, atribut, pemilik atau jenis, atau tanpa
  urutan. *Urutan terbalik* membaliknya.
- *Ukuran direktori* menghitung ukuran setiap direktori dan menampilkannya.
- *Berkas saat ini*, *Berkas terpilih*, *Total* dan *Ruang kosong* memilih baris yang ditampilkan di bawah daftar.
- *Sorot berkas* mewarnai berkas menurut jenisnya.
- *Eksekusi dulu* dan *Arsip dulu* mendaftar berkas-berkas itu sebelum yang lain.
- *Mask berkas* membatasi panel pada berkas yang cocok dengan [masker](#masker-berkas).

## Filter

`Alt+Del`, atau *Panel > Pemilihan > Filter lanjutan*, memilih berkas mana yang ditampilkan panel menurut
ekstensinya. Kotak ini mendaftar `*` dan satu masker untuk setiap ekstensi yang ditemukan di direktori.

![Kotak Filter: satu masker untuk setiap ekstensi di direktori, dua di antaranya ditandai](shots/filter.svg)

- `Space` atau `Ins` menandai masker dan pindah ke berikutnya. `+` menandai semuanya, `-` tidak satu pun, dan `*`
  membalik tandanya.
- *Tampil* membuat panel menampilkan masker yang ditandai, atau masker di bawah kursor jika tidak ada yang
  ditandai.
- *Sembunyi* membuat panel tidak menampilkannya.
- *Tutup* menutup kotak. Kotak tetap terbuka setelah *Tampil* dan *Sembunyi*, sehingga Anda dapat terus memilih.

Memilih `*` menampilkan semuanya lagi.

## Cari berkas

`Alt+F7`, atau *Berkas > Cari*, mencari berkas menurut nama dan menurut isinya.

![Kotak Cari Berkas: masker berkas, teks yang dicari, opsi, dan cakupan](shots/find-file.svg)

- *Mask berkas* adalah nama yang dicari. Kata biasa tanpa `*` dan tanpa titik menemukan setiap nama yang diawali
  kata itu.
- *Teks dicari* membatasi pencarian pada berkas yang memuat teks itu. Biarkan kosong untuk mencari menurut nama
  saja.

### Opsi

- *Pencarian lanjutan* juga menerapkan batasan yang diatur dengan tombol *Lanjutan*.
- *Peka huruf besar* membedakan huruf besar dari huruf kecil dalam teks.
- *Pencarian rekursif* juga mencari di subdirektori.
- *Kata utuh* melewati teks yang merupakan bagian dari kata yang lebih panjang.
- *Ekspresi reguler* membaca teks sebagai ekspresi reguler, yang dicocokkan melintasi baris.

### Cakupan

- *Seluruh disk* mencari di seluruh disk tempat panel berada.
- *Direktori saat ini* mencari di direktori panel.
- *Semua drive* mencari di setiap disk.

### Hasilnya

Berkas yang ditemukan didaftar di panel, dengan judul *Cari:* dan maskernya. Anda dapat melihat, menyunting,
menyalin, dan menghapusnya di sana seperti berkas lainnya; baris di bawah panel menyebutkan di direktori mana
masing-masing berada. `Enter` pada `..` kembali ke direktori tempat Anda memulai pencarian.

### Pencarian lanjutan

Tombol *Lanjutan* mengatur batasan yang berlaku selama *Pencarian lanjutan* dicentang:

- *Tanggal setelah* dan *Tanggal sebelum* membatasi berkas menurut waktu perubahannya. Tanggal ditulis
  tahun-bulan-hari, seperti `2026-01-31`.
- *Ukuran lebih dari* dan *Ukuran kurang dari* membatasinya menurut ukuran.
- *Jenis* membatasinya pada berkas eksekusi, tautan simbolik, berkas tersembunyi, berkas hanya-baca, atau tautan
  rusak.

*Kosongkan* menghapus semua batasan.

### Ganti dalam berkas

`Alt+Shift+F7` membuka kotak yang sama dengan satu baris tambahan, *Ganti dengan*. Kotak ini menemukan berkas
dengan cara yang sama dan mengganti teks di masing-masing berkas.

## Membuat berkas daftar

`Alt+L`, atau *Panel > Buat berkas daftar*, menulis nama berkas bertanda ke dalam berkas teks.

![Kotak Buat Berkas Daftar: nama daftar, tindakan untuk setiap berkas, dan dua opsi](shots/make-list.svg)

- *Nama berkas* adalah berkas yang akan ditulis. Jika berkas itu sudah ada, Anda ditanya apakah akan menggantinya
  atau menambahkan ke akhirnya.
- *Tindakan*, jika diisi, mengubah daftar menjadi skrip: satu baris per berkas, dengan nama berkas dimasukkan ke
  dalam teks yang Anda berikan. Beberapa baris per berkas dipisahkan dengan `;`.
- *Simpan jalur ke berkas daftar* menulis seluruh jalur setiap berkas, bukan hanya namanya.
- *Tentukan otomatis perlunya jalur* menulis jalur hanya untuk berkas yang tidak berada di direktori berkas daftar
  itu sendiri.

Dalam tindakan, karakter-karakter berikut mewakili bagian dari nama setiap berkas:

| Anda menulis | Menjadi |
|---|---|
| `!` | Nama tanpa ekstensinya |
| `.!` | Ekstensi, beserta titiknya |
| `!\` | Direktori berkas, diakhiri `/` |
| `!/` | Direktori berkas, tanpa `/` di akhir |
| `!!` | Sebuah `!` |

Tindakan yang tidak memuat satu pun dari karakter ini mendapat nama berkas ditambahkan di akhirnya: `cp` menjadi
`cp name`.

## Pilih grup

`Gray +` menandai berkas di panel yang cocok dengan [masker berkas](#masker-berkas), dan `Gray -` menghapus tandanya.
Keduanya juga ada sebagai *Pilih grup* dan *Batal pilih grup* di menu *Panel*.

![Kotak Pilih, dengan masker berkas dan opsi Mask kecuali](shots/select-group.svg)

*Mask kecuali* membalik masker: berkas yang tidak cocok dengannya yang ditandai atau dihapus tandanya.

## Atur kolom

`Alt+K`, atau *Panel > Atur kolom*, memilih apa yang ditampilkan tampilan rinci di samping setiap nama: *Ukuran*,
*Atribut*, *Tautan*, *Pemilik* dan *Tanggal*.

![Kotak Atur Kolom, dengan Ukuran dan Tanggal dicentang](shots/columns-setup.svg)

- *OK* menampilkan kolom yang dicentang.
- *Ringkas* hanya menampilkan nama.
- *Lengkap* menampilkan setiap kolom kecuali *Tautan*.

Kolom yang dimiliki panel baru saat mulai ada di halaman [Kolom](settings.md#kolom) di pengaturan.

## Cari duplikat

*Panel > Cari duplikat* mencari di bawah direktori panel berkas-berkas yang isinya sama dan mendaftarnya di panel,
seperti yang dilakukan pencarian.

![Kotak Cari duplikat: masker berkas untuk gambar, ukuran minimum, dan Cari di subdirektori dicentang](shots/find-duplicates.svg)

- *Mask berkas* memilih berkas mana yang dibandingkan.
- *Ukuran minimum* tidak menyertakan berkas yang lebih kecil.
- *Cari di subdirektori* juga mencari di direktori di bawahnya.

Kelompok yang paling banyak membuang ruang muncul lebih dulu, dan berkas dalam satu kelompok tetap bersama apa
pun urutan panelnya. Tidak ada yang ditandai: tandai salinan yang tidak Anda inginkan dan hapus dengan `F8`.
Tautan simbolik dilewati, dan dua nama bertautan keras dari satu berkas tidak dihitung sebagai duplikat.

## Perintah ke panel

`Alt+Y`, atau *Panel > Perintah ke panel*, menjalankan perintah shell di direktori panel dan mendaftar berkas yang
dicetaknya, satu nama berkas per baris, sebagai isi panel. Ini untuk perintah yang menjawab "berkas yang mana?":

![Kotak Perintah ke panel dengan git ls-files --modified diketikkan](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Baris perintah yang diawali `|` melakukan hal yang sama tanpa kotak.

## Riwayat direktori

`Alt+BkSp`, atau *Panel > Riwayat direktori*, mendaftar direktori yang pernah dikunjungi panel, yang terakhir
lebih dulu. *Ke sana* membuka direktori di bawah kursor di panel aktif, dan *Hapus catatan* menghapusnya dari
daftar.

![Kotak Riwayat Direktori: tujuh direktori, yang terakhir dikunjungi lebih dulu, dan tombol Ke sana, Hapus catatan dan Batal](shots/directory-history.svg)

## Mengingat direktori

*Panel > Ingat untuk direktori ini* menyimpan urutan, tampilan, dan masker berkas yang ditampilkan panel saat ini,
dan memakainya setiap kali sebuah panel berada di direktori itu. *Juga untuk subdirektorinya* menampilkan setiap
direktori di bawahnya dengan cara yang sama, kecuali ada yang diingat untuk dirinya sendiri.

*Daftar direktori yang diingat* menampilkan direktori yang diingat. `Enter` pergi ke salah satunya, dan `Del`
melupakannya.
