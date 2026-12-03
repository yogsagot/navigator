# Menyalin dan menempel di Navigator

Menyalin dan menempel di dalam program terminal tidak sesederhana kelihatannya. Navigator tidak memiliki jendela
sendiri, sehingga ia tidak dapat berbicara langsung dengan papan klip desktop Anda seperti yang dilakukan editor
grafis. Ada dua cara baginya untuk menjangkau papan klip:

- **Alat papan klip kecil** yang terpasang di komputer Anda (`xclip` atau `xsel` di X11, `wl-clipboard` di Wayland).
  Navigator menyerahkan teks kepada alat itu, dan alat itu menaruhnya di papan klip. Inilah cara yang andal.
- **Terminal Anda.** Navigator dapat meminta terminal menaruh teks di papan klip, atau membacanya kembali. Sebagian
  terminal melakukannya, sebagian bertanya kepada Anda terlebih dahulu, dan sebagian sama sekali mengabaikan
  permintaan itu.

Selain itu, terminal menyimpan beberapa tombol untuk dirinya sendiri, sehingga tombol yang menyalin di satu terminal
mungkin tidak pernah sampai ke Navigator di terminal lain. Panduan ini menjelaskan apa yang berfungsi di mana, dan
cara menyiapkan semuanya agar langsung berfungsi.

## Mulai cepat

1. **Pasang alat papan klip.** Cari tahu jenis sesi desktop yang Anda jalankan:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Lalu pasang alat yang sesuai:

   | Sesi      | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` berfungsi sama baiknya dengan `xclip`; Anda hanya memerlukan salah satunya.

2. **Di penyunting, gunakan Ctrl+C, Ctrl+X, dan Ctrl+V.** Tombol-tombol ini berfungsi di setiap terminal yang sejauh
   ini telah diuji.

3. **Jika Anda memakai Ghostty**, tambahkan baris-baris berikut ke `~/.config/ghostty/config` (atau `config.ghostty`)
   lalu mulai ulang Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Hanya itu yang diperlukan kebanyakan orang. Sisa panduan ini adalah rincian di baliknya. Menjalankan Navigator di
server melalui ssh? Lihat [Di server jarak jauh melalui ssh](#di-server-jarak-jauh-melalui-ssh).

## Tombol

Tombolnya bergantung pada tempat Anda berada di Navigator.

### Di penyunting (F4)

| Untuk                                      | Tekan                               |
|--------------------------------------------|-------------------------------------|
| Menyalin                                   | **Ctrl+C**, Ctrl+Ins atau Ctrl+Alt+C |
| Memotong                                   | **Ctrl+X**, Shift+Del atau Ctrl+Alt+X |
| Menempel                                   | **Ctrl+V**, Shift+Ins atau Ctrl+Alt+V |
| Menghapus blok bertanda tanpa menyalinnya  | Ctrl+Del                            |

Keempatnya juga ada di bagian atas menu **Editor** (di bilah menu selama sebuah penyunting aktif).

Salin dan Potong bekerja pada blok bertanda. Untuk menandai blok, tahan Shift sambil menggerakkan kursor, atau seret
dengan tetikus.

Ada tiga set tombol karena tidak ada satu set pun yang berfungsi di mana saja:

- **Ctrl+Ins / Shift+Del / Shift+Ins** adalah tombol asli DOS Navigator. Sebagian terminal menyimpan Ctrl+Ins dan
  Shift+Ins untuk dirinya sendiri (lihat [Catatan terminal](#catatan-terminal)).
- **Ctrl+C / Ctrl+X / Ctrl+V** adalah tombol yang dipakai semua program lain.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** adalah set cadangan, seandainya terminal atau desktop Anda mengambil dua
  set yang lain.

> **Beralih dari DOS Navigator?** Penyuntingnya memakai Ctrl+C, Ctrl+X, dan Ctrl+V untuk Page Down, kursor turun, dan
> pengalih sisip/timpa (tombol WordStar). Navigator memakainya untuk papan klip. PgDn, Down, dan Ins tetap melakukan
> tugas-tugas itu. Tombol WordStar lainnya (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S, dan seterusnya) juga tidak terpasang
> secara bawaan; muat `keybindings_wordstar.ini` dari Opsi > Konfigurasi > Tombol pintas > Muat untuk
> mendapatkannya kembali, atau `keybindings_dn151.ini` untuk mendapatkan juga Ctrl+C/X/V milik DN.

### Di baris masukan kotak dialog dan di baris perintah

| Untuk    | Tekan                                                                                                         |
|----------|---------------------------------------------------------------------------------------------------------------|
| Menyalin | Ctrl+Ins: menyalin pilihan, atau seluruh baris jika tidak ada yang dipilih. Ctrl+C menyalin pilihan.           |
| Memotong | Shift+Del                                                                                                     |
| Menempel | Shift+Ins atau Ctrl+V                                                                                         |

Untuk memilih teks di sebuah baris, tahan Shift dan gerakkan kursor, atau seret dengan tetikus.

Di baris perintah di bawah panel, **Ctrl+E dan Ctrl+X bergerak mundur dan maju melalui riwayat perintah**, sehingga
Ctrl+X tidak memotong di sana.

### Di konsol (Ctrl+O)

Pilih teks dengan menyeret tetikus, atau klik ganda sebuah kata. Lalu:

| Untuk    | Tekan                                                                        |
|----------|------------------------------------------------------------------------------|
| Menyalin | Ctrl+Ins, atau Ctrl+C saat tidak ada program yang berjalan                   |
| Menempel | Tombol tempel milik terminal Anda (biasanya Ctrl+Shift+V), atau klik tengah  |

Saat sebuah program berjalan di konsol, Ctrl+C diteruskan ke program itu (biasanya untuk menghentikannya), seperti
yang Anda harapkan. Teks yang Anda tempel juga diteruskan ke program yang sedang berjalan.

### Cara lain untuk menyalin

- **Kalkulator**: tombol *Salin* (Classic) dan *Kalkulator > Salin* (di setiap tampilan) menaruh hasilnya di papan
  klip.
- **Penangkap layar** (Alt+Shift+Ins): pindahkan dan ubah ukuran area dengan tombol panah dan Shift+panah, lalu tekan
  Enter untuk menyalin bagian layar itu sebagai teks -- atau seret area itu dengan tetikus, dan area itu disalin saat
  Anda melepaskannya. Esc atau klik kanan keluar tanpa menyalin.
- **Jumlah kolom** (Alt+Ins di penyunting, dengan blok vertikal aktif): menjumlahkan angka-angka di kolom bertanda
  dan menaruh totalnya di papan klip.

## Tetikus dan pilihan primer

Di Linux sebenarnya ada dua papan klip:

- **papan klip**, diisi oleh Salin dan dibaca oleh Tempel;
- **pilihan primer**, diisi hanya dengan memilih teks dan ditempel dengan tombol tengah tetikus.

Navigator mengikuti konvensi yang sama. Saat Anda menyeret di atas teks di penyunting, konsol, atau baris masukan,
teks itu menjadi pilihan primer, dan **klik tengah** menempelkan pilihan primer. **Klik ganda** memilih satu kata.

Karena Navigator sendiri memakai tetikus, pemilihan teks dengan tetikus milik terminal Anda tidak terjangkau selama
Navigator berjalan. Untuk tetap memakainya (memilih teks dengan cara terminal, atau membuka menu klik kanannya),
**tahan Shift** sambil menyeret atau mengklik. Cara ini berfungsi di kebanyakan terminal.

## Tempel milik terminal Anda

Terminal Anda memiliki tombol tempel sendiri, biasanya **Ctrl+Shift+V**, dan butir Paste di menunya. Penempelan itu
dilakukan oleh terminal: terminal mengetikkan isi papan klip desktop ke Navigator seolah-olah Anda yang mengetiknya.
Cara ini berfungsi apa pun pengaturan Navigator dan baik ada maupun tidak ada alat papan klip yang terpasang.

Inilah sebabnya menempel teks yang disalin di program lain bisa berfungsi dengan baik sementara menyalin *keluar
dari* Navigator tidak: arah pertama adalah tugas terminal, arah kedua tugas Navigator.

## Pengaturan "Pakai papan klip sistem"

**Opsi > Konfigurasi > Pengaturan Sistem > Pakai papan klip sistem**

- **Aktif** (bawaan): Salin menaruh teks di papan klip desktop Anda, sehingga program lain dapat menempelnya, dan
  Tempel membaca papan klip desktop.
- **Nonaktif**: Navigator menyimpan papan klip pribadinya sendiri, seperti DOS Navigator dulu. Tidak ada yang Anda
  salin yang keluar dari Navigator. Tempel milik terminal Anda (Ctrl+Shift+V) tetap memasukkan apa pun yang ada di
  papan klip desktop.

Navigator selalu menyimpan salinannya sendiri dari hal terakhir yang Anda salin, bagaimanapun pengaturan ini dipasang.

## Catatan terminal

Sebagian terminal menyimpan tombol untuk dirinya sendiri sebelum Navigator sempat menerimanya, dan terminal-terminal
itu berbeda dalam hal apakah mereka mengizinkan program memakai papan klip.

| Terminal                                  | Diambil untuk dirinya sendiri                 | Mengizinkan Navigator memakai papan klip | Yang perlu dilakukan                       |
|-------------------------------------------|-----------------------------------------------|------------------------------------------|--------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Salin: ya. Tempel: bertanya dulu kepada Anda | Lepaskan ikatan tombol-tombol itu (di bawah) |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (tidak dapat diubah)      | Tidak                                    | Pasang alat papan klip; gunakan Ctrl+C/X/V |
| **PyCharm dan terminal JetBrains lainnya** | –                                            | Tidak                                    | Pasang alat papan klip                     |

### Ghostty

Secara bawaan Ghostty memakai **Ctrl+Ins** untuk menyalin pilihannya sendiri dan **Shift+Ins** untuk menempel
pilihan primer, sehingga tombol-tombol itu tidak pernah sampai ke Navigator. Ghostty juga memakai Shift+PgUp,
Shift+PgDn, Shift+Home, dan Shift+End untuk menggulir, padahal penyunting memerlukannya untuk menandai teks.
Tambahkan ini ke berkas konfigurasi Ghostty lalu mulai ulang Ghostty (tutup setiap jendela; tab baru tidak cukup):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Anda tetap dapat menyalin dan menempel di Ghostty sendiri dengan Ctrl+Shift+C dan Ctrl+Shift+V.

Ghostty meminta izin sebelum sebuah program boleh *membaca* papan klip. Jika Anda tidak memasang alat papan klip,
Navigator tidak menunggu jawaban Anda dan menempelkan salinan terakhirnya sendiri. Agar Navigator dapat membaca papan
klip tanpa bertanya, tambahkan:

```
clipboard-read = allow
```

Untuk melihat tombol mana saja yang diikat Ghostty, jalankan `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Terminal-terminal ini semuanya dibangun di atas pustaka yang sama (VTE), yang menangani sendiri **Ctrl+Ins** (salin)
dan **Shift+Ins** (tempel pilihan primer). Tidak ada pengaturan untuk mengembalikan tombol-tombol ini, jadi gunakan
**Ctrl+C / Ctrl+X / Ctrl+V** (atau Ctrl+Alt+C / X / V) sebagai gantinya.

Terminal-terminal ini juga mengabaikan permintaan program untuk memakai papan klip, sehingga **alat papan klip
wajib ada** untuk menyalin keluar dari Navigator.

Di **xfce4-terminal**, buka juga *Edit > Preferences > Advanced* dan aktifkan **Disable all menu access keys** dan
**Disable menu shortcut key**. Jika tidak, terminal membuka menunya sendiri pada Alt+E, Alt+F, Alt+V, Alt+T, Alt+B,
Alt+H, dan F10, yang dipakai Navigator. Ini tidak ada hubungannya dengan papan klip, tetapi inilah hal berikutnya yang
akan Anda temui.

### PyCharm dan IDE JetBrains lainnya

Terminal bawaannya mengabaikan permintaan program untuk memakai papan klip, jadi pasanglah alat papan klip. Dengan
*Pakai papan klip sistem* nonaktif, menyalin dan menempel di dalam Navigator berfungsi tanpa alat itu.

## Tanpa alat papan klip

Navigator tetap berfungsi tanpa alat papan klip yang terpasang:

- Menyalin dan menempel **di dalam Navigator** berfungsi. Saat papan klip desktop tidak dapat dibaca, Navigator
  menempelkan salinan terakhirnya sendiri. Saat hal ini pertama kali terjadi, sebuah pesan menyarankan pemasangan alat
  papan klip.
- Menyalin **keluar dari Navigator** ke program lain hanya berfungsi jika terminal Anda menerima permintaannya
  (Ghostty menerima; xfce4-terminal, GNOME Terminal, dan PyCharm tidak).
- Menempel **ke dalam Navigator** dari program lain selalu berfungsi dengan tombol tempel milik terminal Anda
  (Ctrl+Shift+V).

Kelemahannya, Tempel milik Navigator kemudian mungkin menempelkan apa yang *terakhir Anda salin di Navigator*, bukan
apa yang Anda salin sesudahnya di program lain.

## Di server jarak jauh melalui ssh

Saat Anda menjalankan Navigator di mesin lain melalui ssh, Navigator berjalan *di sana*, tetapi papan klip yang Anda
inginkan ada di komputer *Anda*. Alat papan klip di server tidak dapat membantu dengan sendirinya: server tidak
memiliki desktop, sehingga `xclip` di sana tidak punya tempat untuk menaruh teks. Ada tiga cara untuk menjembatani
celah ini, dan Anda dapat memakai lebih dari satu.

**Menyalin dan menempel di dalam Navigator selalu berfungsi**, apa pun yang Anda siapkan. Saat papan klip di komputer
Anda tidak terjangkau, Navigator menempelkan salinan terakhirnya sendiri.

### Menempel masuk: tombol tempel terminal Anda

Tempel milik terminal Anda (biasanya **Ctrl+Shift+V**, atau menunya) mengetikkan papan klip lokal Anda ke sesi ssh.
Cara ini tidak memerlukan persiapan apa pun dan merupakan cara tercepat untuk membawa masuk teks dari komputer Anda,
karena tidak ada yang perlu dikirim balik untuk mengambilnya. Tombol Tempel milik Navigator hanya diperlukan untuk
teks yang Anda salin di dalam Navigator.

### Menyalin keluar: terminal Anda (OSC 52)

Navigator meminta terminal lokal Anda menaruh teks yang disalin di papan klip Anda, memakai fitur terminal yang
disebut OSC 52. Permintaan itu berjalan melalui koneksi ssh seperti keluaran lainnya, sehingga tidak memerlukan apa
pun di server. Apakah cara ini berfungsi bergantung pada terminal **lokal** Anda:

| Terminal                                  | Menyalin keluar                                  |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Berfungsi                                        |
| kitty                                     | Berfungsi (`clipboard_control` harus mengizinkan `write-clipboard`, seperti bawaannya) |
| Alacritty                                 | Berfungsi (`osc52` di `[terminal]` tidak boleh `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Tidak didukung; gunakan penerusan X11 (di bawah) |
| PyCharm dan terminal JetBrains lainnya    | Tidak didukung                                   |

Untuk menguji terminal Anda tanpa Navigator, jalankan ini di server lalu tempel di komputer Anda:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Jika `hello` sampai, menyalin keluar dari Navigator juga berfungsi. Jika tidak, terminal Anda mengabaikan OSC 52.

OSC 52 juga dapat *membaca* papan klip, tetapi kebanyakan terminal menolak atau bertanya dulu kepada Anda, jadi untuk
menempel masuk, gunakan tombol tempel terminal.

### Dua arah: penerusan X11

ssh dapat membawa koneksi X11 dari server kembali ke komputer Anda. Server kemudian mendapatkan `DISPLAY` yang
mengarah ke desktop Anda, dan alat papan klip Navigator di server menjangkau papan klip **Anda**, untuk menyalin dan
untuk menempel, apa pun yang didukung terminal Anda.

Anda memerlukan:

- **Di komputer Anda**: sebuah server X. Setiap desktop X11 memilikinya; di Wayland, XWayland melakukan tugas itu dan
  berbagi papan klip dengan program Wayland.
- **Di server**: `xclip` (atau `xsel`) dan `xauth` (`sudo apt install xclip xauth`, atau `sudo dnf install xclip
  xorg-x11-xauth`), serta `X11Forwarding yes` di `/etc/ssh/sshd_config`, yang sudah diatur oleh kebanyakan
  distribusi. Periksa dengan `sudo sshd -T | grep -i x11forwarding`.

Lalu sambungkan dengan **`-Y`**:

```sh
ssh -Y user@server
```

Pada kali pertama, Anda mungkin melihat `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Itu tidak
berbahaya: `xauth` membuat berkasnya dan pesan itu tidak muncul lagi. Untuk memeriksa bahwa semuanya berfungsi:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Jalankan Navigator dari sesi yang sama itu, dengan *Pakai papan klip sistem* aktif. Untuk meneruskan X11 setiap kali
Anda tersambung ke server itu, tambahkan ini ke `~/.ssh/config` di komputer Anda:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Hal-hal yang perlu diketahui:

- **Keamanan.** `-Y` memercayakan sesi X Anda kepada server: sebuah program di sana, atau siapa pun yang memiliki
  akses root di sana, dapat membaca ketukan tombol, layar, dan papan klip Anda selama Anda tersambung. Gunakan hanya
  dengan server yang Anda percayai. `-X` biasa membatasi server, tetapi pembatasan itu juga dapat menghalangi `xclip`
  membaca papan klip Anda, sehingga menempel mungkin tidak berfungsi.
- **Menempel memiliki sedikit jeda.** Setiap penempelan di Navigator menjalankan `xclip` di server, yang mengambil
  papan klip Anda melalui jaringan. Beberapa ratus milidetik adalah hal biasa melalui internet. Tombol tempel terminal
  Anda menghindari perjalanan bolak-balik itu. Jika pengambilan memakan waktu lebih dari 2 detik, Navigator menyerah
  dan menempelkan salinan terakhirnya sendiri.
- **Salinan dapat hilang saat Anda memutus sambungan.** `xclip` terus menyajikan teks yang disalin dari server, jadi
  tempelkan di suatu tempat di komputer Anda sebelum keluar jika Anda memerlukannya sesudahnya.

### Di tmux atau screen

Di dalam **tmux**, izinkan tmux meneruskan permintaan salin OSC 52 ke terminal Anda dengan menambahkan ini ke
`~/.tmux.conf`:

```
set -g set-clipboard on
```

Penerusan X11 berfungsi di tmux selama sesi tmux itu dimulai dari sesi ssh dengan penerusan. Sesi yang dibuat lebih
awal, atau disambungkan kembali dari koneksi baru, tetap memakai `DISPLAY` yang lama. Jalankan `export DISPLAY=...`
dengan nilai baru di sana, atau jalankan Navigator di jendela tmux baru.

Jika sebuah terminal mencetak karakter sampah saat Anda menyalin, Anda dapat mematikan jalur lewat terminal dengan
menjalankan Navigator memakai `NAVKIT_CLIPBOARD=off nav`.

## Pemecahan masalah

**Salin tidak melakukan apa-apa, atau teks tidak sampai di program lain.**
Tidak ada alat papan klip yang terpasang, dan terminal Anda mengabaikan permintaan Navigator. Pasang `xclip` atau
`wl-clipboard` (lihat [Mulai cepat](#mulai-cepat)).

**Tempel menempelkan teks lama, bukan yang baru saja saya salin di program lain.**
Navigator tidak dapat membaca papan klip desktop dan memakai salinan terakhirnya sendiri. Pasang alat papan klip. Di
Ghostty Anda juga dapat mengatur `clipboard-read = allow`. Sampai saat itu, gunakan tombol tempel terminal Anda
(Ctrl+Shift+V).

**Shift+Ins menempelkan sesuatu yang berbeda dari Ctrl+V.**
Terminal Anda menangkap Shift+Ins dan menempelkan *pilihan primer* (teks terakhir yang Anda sorot di mana pun) alih-alih
papan klip. Di Ghostty, lepaskan ikatannya seperti yang ditunjukkan di atas. Di xfce4-terminal dan GNOME Terminal,
gunakan Ctrl+V.

**Sebuah tombol sama sekali tidak melakukan apa-apa.**
Terminal atau desktop Anda kemungkinan menyimpan tombol itu. Dari salinan kode sumber Navigator Anda dapat melihat apa
yang sebenarnya sampai:

```sh
./venv/bin/python tools/keyprobe.py
```

Tekan tombol itu. Jika tidak ada yang tercetak, terminal menyimpannya. Tekan `q` dua kali untuk keluar. Gunakan
tombol lain yang tercantum di atas, atau ikat tombol Anda sendiri (bagian berikutnya).

**Melalui ssh, teks yang disalin tidak pernah sampai ke komputer saya.**
Server tidak memiliki desktop, dan terminal lokal Anda mengabaikan OSC 52. Gunakan penerusan X11 (`ssh -Y`), atau
terminal yang mendukung OSC 52; lihat [Di server jarak jauh melalui ssh](#di-server-jarak-jauh-melalui-ssh).

**Melalui ssh, menempel butuh waktu sebentar.**
Dengan penerusan X11, setiap penempelan mengambil papan klip Anda melalui jaringan. Gunakan tombol tempel terminal
Anda (Ctrl+Shift+V) untuk teks dari komputer Anda; tombol itu tidak memerlukan perjalanan bolak-balik.

**Berfungsi di satu terminal dan tidak di terminal lain.**
Itu memang wajar. Periksa terminal tersebut di [Catatan terminal](#catatan-terminal).

## Mengubah tombol

Setiap tombol dapat Anda ubah di **Opsi > Konfigurasi > Tombol pintas**, atau di
`~/.config/navigator/keybindings.ini`. Sebuah perintah dapat memiliki beberapa tombol, dipisahkan dengan koma:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Sebuah tombol hanya dapat menjadi milik satu perintah di tempat yang sama. Untuk memberikan Ctrl+C kepada hal lain di
penyunting, cabut dulu tombol itu dari `clipboard_copy`.

Navigator menulis berkas itu dengan semua nilai bawaannya saat pertama kali dijalankan, dan mempertahankan apa yang
tertulis di sana. Jika berkas Anda lebih lama daripada suatu perubahan pada nilai bawaan, berkas itu mempertahankan
tombol lama Anda. Pilih perintahnya di kotak dialog Tombol pintas lalu tekan **Bawaan** untuk mengambil tombol yang
baru.
