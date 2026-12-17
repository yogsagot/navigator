# Git

Plugin git membawa git ke Navigator: status setiap berkas dan branch di panel, serta alat git PyCharm -- riwayat
repositori beserta branch-nya, jendela untuk men-stage dan meng-commit perubahan, dan kotak branch. Plugin ini bekerja
pada repositori tempat panel aktif berada dan menjalankan perintah `git` sendiri, sehingga yang dibutuhkan hanyalah git
yang terpasang.

| Perintah | Tombol | Yang dibuka |
|---|---|---|
| `Utilitas > Plugin > Git > Log` | `Ctrl+Shift+G` | [Log](#log) |
| `Utilitas > Plugin > Git > Commit...` | `Alt+Shift+G` | [Jendela Commit](#jendela-commit) |
| `Utilitas > Plugin > Git > Branch...` | `Ctrl+Shift+B` | [Branch](#branch) |

Tombol yang sudah dipakai plugin lain atau tombol pintas Anda sendiri dibiarkan kosong;
`Opsi > Konfigurasi > Tombol pintas` mencantumkan tombol jendela-jendela ini di bawah *Log git* dan *Commit git*. Di
luar repositori, perintah-perintah ini berwarna abu-abu, dan menu menyebutkan alasannya. Menu klik kanan sebuah berkas
di panel (di bawah *Plugin*) memiliki *Git: riwayat berkas ini*, yang membuka Log khusus berkas itu.

## Log

Branch ada di sebelah kiri: *Semua branch*, branch yang sedang di-checkout (*HEAD*), branch lokal, branch remote
dikelompokkan per remote, dan tag. `Enter` pada salah satunya menampilkan riwayatnya.

Commit ada di sebelah kanan, yang terbaru di atas, masing-masing dengan grafik commit, branch dan tag yang menunjuk ke
sana, subjek, penulis, tanggal, dan hash pendeknya. Ketikan masuk ke baris *Filter* di atasnya, yang menyisakan commit
yang subjek, penulis, atau hash-nya memuat setiap kata yang diketik. Log membaca commit sebanyak yang ditetapkan
`Opsi > Pengaturan > Git` (awalnya 1000).

Di bawah commit ada commit yang berada di bawah kursor (hash, penulis, tanggal, dan seluruh pesannya) serta berkas
yang diubahnya. `Enter` atau `F3` pada sebuah berkas menampilkannya berdampingan dengan versinya sebelum commit itu.

| Tombol | Fungsinya |
|---|---|
| `Tab`, `Shift+Tab` | Berpindah antara branch, commit, dan berkas |
| `Enter` | Pada branch, menampilkan riwayatnya; pada commit, menuju berkasnya; pada berkas, menampilkan perubahannya |
| `F3` | Berkas di bawah kursor berdampingan dengan versinya sebelum commit |
| `Ctrl+A` | Riwayat semua branch |
| `Ctrl+R` | Membaca ulang repositori |
| `Esc` | Menutup jendela |

## Jendela Commit

Perubahan di pohon kerja, di bawah *Konflik*, *Di-stage*, *Perubahan*, dan *Tidak dilacak*, setiap berkas dengan
huruf yang diberikan panel kepadanya: `M` diubah, `A` ditambahkan, `D` dihapus, `R` diganti nama, `?` tidak dilacak,
`U` dalam konflik. Berkas yang berubah baik pada yang sudah di-stage maupun sesudahnya tercantum dua kali.

| Tombol | Fungsinya |
|---|---|
| `Space`, `Ins` | Men-stage berkas di bawah kursor, atau membatalkan stage-nya jika sudah di-stage; pada judul grup, seluruh grup. Men-stage berkas yang berkonflik menandainya sebagai terselesaikan |
| `Gray +`, `Gray -` | Men-stage semua perubahan, membatalkan stage semuanya |
| `Enter`, `F3` | Berkas berdampingan dengan versi lainnya: berkas yang di-stage dengan versi HEAD, yang lain dengan yang di-stage |
| `F4` | Menyunting berkas |
| `Ctrl+Enter` | Commit |
| `Ctrl+R` | Membaca ulang pohon kerja |

Tulis pesan di baris *Pesan*, atau seluruhnya di editor Navigator dengan *Pesan...*: simpan di sana, dan jendela
mengambilnya kembali. Centang *Perbaiki* untuk mengubah commit terakhir alih-alih membuat yang baru; pesan yang kosong
lalu diisi dengan pesan commit terakhir. *Commit* berwarna abu-abu sampai ada yang di-stage dan ada pesannya.
*Kembalikan...* membatalkan perubahan pada berkas di bawah kursor (atau pada seluruh grup, di judulnya) setelah
bertanya; berkas yang tidak dilacak git dibiarkan.

Jendela membaca ulang pohon kerja setiap kali Navigator menyimpan berkas atau selesai menyalin, memindahkan, atau
menghapus.

Plugin lain dapat menambahkan cara menulis pesan ke menu *Git* jendela ini: *Sarankan pesan (Asisten)...* dari
plugin assistant menuliskannya dari apa yang sudah di-stage.

## Branch

Kotak berisi branch: judulnya adalah branch yang sedang di-checkout, lalu *Branch baru...*, *Checkout tag atau
revisi...*, branch lokal, dan branch remote. Memilih sebuah branch membuka apa yang dapat dilakukan padanya:

- *Checkout* beralih ke branch itu. Branch remote di-checkout sebagai branch lokal baru yang mengikutinya.
- *Branch baru dari...* membuat branch yang dimulai di sana dan men-checkout-nya.
- *Merge ke yang aktif* menggabungkannya ke branch yang sedang di-checkout. Jika merge berhenti karena konflik, sebuah
  kotak memberitahukannya: selesaikan konfliknya, stage berkasnya di jendela Commit, lalu commit.
- *Ganti nama...* mengganti nama branch lokal.
- *Hapus* menghapus branch lokal setelah bertanya. Branch yang commit-nya tidak ada di branch lain mana pun baru
  dihapus setelah pertanyaan kedua.

Jika git menolak (misalnya ada perubahan di pohon kerja yang akan tertimpa oleh checkout), pesan git sendiri
ditampilkan. Setelah setiap perubahan, panel dan jendela plugin yang terbuka membaca ulang repositori.

## Status di panel

Di pohon kerja git, setiap berkas dan direktori yang dicantumkan panel diakhiri sebuah huruf, dalam warna entri *VCS*
di `Opsi > Warna`:

| Huruf | Arti |
|---|---|
| `M` | Diubah |
| `A` | Ditambahkan (di-stage) |
| `D` | Dihapus |
| `R` | Diganti nama atau disalin |
| `?` | Tidak dilacak |
| `!` | Diabaikan |
| `U` | Belum di-merge: konflik yang harus diselesaikan |

Direktori mengambil huruf terkuat dari apa yang berubah di bawahnya (`U`, lalu `M`, `D`, `R`, `A`, `?`); berkas yang
diabaikan tidak memengaruhi direktorinya. Judul panel menyebut branch, beserta seberapa jauh branch itu di depan dan di
belakang upstream-nya (`main ↑2↓1`; HEAD yang terlepas menampilkan commit-nya), dan tooltip judul mengatakan hal yang
sama dengan kata-kata. Branch mengalah sebelum path terpotong terlalu pendek untuk dibaca.

Git dibaca setelah setiap pencantuman, di thread milik plugin sendiri, sehingga `git status` yang lambat tidak pernah
menahan panel. Dengan *Perbarui panel otomatis* aktif (`Opsi > Pengelola Berkas > Atur`), `git add` atau
`git commit` yang dilakukan di luar Navigator langsung terlihat. Hanya disk lokal yang dibaca, tidak pernah arsip atau
daftar *Cari:*.

## Pengaturan

`Opsi > Pengaturan > Git`:

| Pengaturan | Fungsinya |
|---|---|
| *Commit dibaca sekali jalan* | Berapa banyak commit yang dibaca Log |
| *Gambar grafik commit* | Grafik di samping subjek |
| *Buka Log pada semua branch* | Log dimulai pada riwayat semua branch, jika tidak pada branch yang sedang di-checkout |
| *Status git* | Huruf setiap berkas dan branch di panel ([Status di panel](#status-di-panel)) |
