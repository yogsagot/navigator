# Tag

Plugin tag memungkinkan Anda memberi tag pada berkas dan direktori dengan kata-kata Anda sendiri ("kerja", "faktur",
"untuk dibaca") dan menemukannya kembali menurut tag. Tag ini sama dengan yang dipakai Dolphin dari KDE: tag disimpan
bersama setiap berkas dalam atribut tambahan `user.xdg.tags` miliknya, sehingga tag yang diberikan di Navigator tampil
di Dolphin dan sebaliknya, dan tag ikut berpindah bersama berkas saat berkas disalin atau dipindahkan ke disk dengan
jenis yang sama.

## Melihat tag

- Nama yang memiliki tag diberi `•` di belakangnya di panel.
- Kotak *Atur Kolom* (`Alt+K`) memiliki kolom *Tag...* untuk tampilan rinci, mati pada awalnya, yang mendaftar tag setiap
  berkas.
- `Alt+B` (urutan) memiliki *menurut tag*: berkas bertag lebih dulu, dikelompokkan menurut tagnya, yang tidak bertag
  paling akhir.

## Memberi tag

Pilih berkas (atau letakkan kursor pada satu berkas) lalu pilih `Utilitas > Plugin > Tag > Tag...`, atau *Tag...* di menu
klik kanan panel (di bawah *Plugin*). Kotak itu menampilkan tag yang dimiliki bersama oleh semua berkas, dipisahkan
koma. Ubah lalu tekan `Enter`:

- tag yang Anda tambahkan ditambahkan ke setiap berkas yang dipilih;
- tag yang Anda hapus dilepas dari setiap berkas yang dipilih;
- tag lain pada setiap berkas dibiarkan apa adanya.

Mengosongkan baris itu melepas tag bersama. Tag tidak boleh mengandung koma.

Tag ditulis dengan cara yang sama seperti atribut berkas (`Alt+E`), sehingga plugin yang menjaga berkas Anda dapat
menolaknya, dan *Sebagai root* ditawarkan jika Anda tidak memiliki izin. `Berkas > Urungkan` (`Ctrl+Z`) mengembalikan
tag seperti semula.

## Mencari menurut tag

`Utilitas > Plugin > Tag > Cari menurut tag...` meminta sebuah tag dan mendaftar setiap berkas dan direktori di bawah
direktori panel yang memilikinya, tanpa membedakan huruf besar dan kecil (`Red` menemukan `red`). Daftar itu adalah
daftar hasil pencarian: kerjakan berkas-berkasnya seperti di panel mana pun, dan `..` membawa Anda kembali.

## Di mana tag berfungsi

Hanya pada berkas di disk komputer ini, dan hanya jika sistem berkas menyimpan atribut tambahan. Sistem berkas Linux
yang umum menyimpannya (ext4, Btrfs, XFS, dan tmpfs pada kernel terbaru); drive FAT dan exFAT tidak, begitu pula
beberapa berbagi jaringan. Berkas di sana memang tidak memiliki tag. Arsip dan panel jarak jauh juga tidak.
