# Salin dan tampal dalam Navigator

Menyalin dan menampal dalam program terminal tidak semudah yang disangka. Navigator tidak memiliki tetingkap, jadi ia
tidak boleh berhubung terus dengan papan keratan desktop anda seperti editor grafik. Ia mempunyai dua cara untuk
mencapainya:

- **Alat papan keratan kecil** yang dipasang pada komputer anda (`xclip` atau `xsel` pada X11, `wl-clipboard` pada
  Wayland). Navigator menyerahkan teks kepada alat itu, dan alat itu meletakkannya pada papan keratan. Inilah cara
  yang boleh dipercayai.
- **Terminal anda.** Navigator boleh meminta terminal meletakkan teks pada papan keratan, atau membacanya semula.
  Sesetengah terminal melakukannya, sesetengah bertanya anda dahulu, dan sesetengah mengabaikan permintaan itu
  sepenuhnya.

Selain itu, terminal menyimpan beberapa kekunci untuk dirinya sendiri, jadi kekunci yang menyalin dalam satu terminal
mungkin tidak pernah sampai kepada Navigator dalam terminal lain. Panduan ini menerangkan apa yang berfungsi di mana,
dan cara menyediakan semuanya supaya ia berfungsi dengan baik.

## Mula pantas

1. **Pasang alat papan keratan.** Ketahui jenis sesi desktop yang anda jalankan:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Kemudian pasang alat untuknya:

   | Sesi      | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` berfungsi sebaik `xclip`; anda hanya memerlukan salah satu daripadanya.

2. **Dalam editor, gunakan Ctrl+C, Ctrl+X dan Ctrl+V.** Ia berfungsi dalam setiap terminal yang diuji setakat ini.

3. **Jika anda menggunakan Ghostty**, tambahkan baris ini pada `~/.config/ghostty/config` (atau `config.ghostty`) dan
   mulakan semula Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Itu sahaja yang diperlukan kebanyakan orang. Selebihnya panduan ini ialah perincian di sebaliknya. Menjalankan
Navigator pada pelayan melalui ssh? Lihat [Pada pelayan jauh melalui ssh](#pada-pelayan-jauh-melalui-ssh).

## Kekunci

Kekunci bergantung pada tempat anda berada dalam Navigator.

### Dalam editor (F4)

| Untuk                                      | Tekan                               |
|--------------------------------------------|-------------------------------------|
| Salin                                      | **Ctrl+C**, Ctrl+Ins atau Ctrl+Alt+C |
| Potong                                     | **Ctrl+X**, Shift+Del atau Ctrl+Alt+X |
| Tampal                                     | **Ctrl+V**, Shift+Ins atau Ctrl+Alt+V |
| Padam blok bertanda tanpa menyalinnya      | Ctrl+Del                            |

Keempat-empatnya juga terdapat di bahagian atas menu **Editor** (pada bar menu semasa editor aktif).

Salin dan Potong berfungsi pada blok bertanda. Untuk menanda blok, tahan Shift sambil menggerakkan kursor, atau seret
dengan tetikus.

Terdapat tiga set kekunci kerana tiada satu set pun yang berfungsi di mana-mana:

- **Ctrl+Ins / Shift+Del / Shift+Ins** ialah kekunci asal DOS Navigator. Sesetengah terminal menyimpan Ctrl+Ins dan
  Shift+Ins untuk dirinya sendiri (lihat [Catatan terminal](#catatan-terminal)).
- **Ctrl+C / Ctrl+X / Ctrl+V** ialah kekunci yang digunakan setiap program lain.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** ialah set simpanan, jika terminal atau desktop anda mengambil dua set yang
  lain.

> **Datang dari DOS Navigator?** Editornya menggunakan Ctrl+C, Ctrl+X dan Ctrl+V untuk Page Down, kursor ke bawah dan
> togol sisip/tulis ganti (kekunci WordStar). Navigator menggunakannya untuk papan keratan. PgDn, Down dan Ins masih
> melakukan tugas itu. Kekunci WordStar yang lain (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S dan seterusnya) juga tidak diikat
> secara lalai; muatkan `keybindings_wordstar.ini` daripada Pilihan > Konfigurasi > Kekunci pintas > Muat untuk
> mendapatkannya semula, atau `keybindings_dn151.ini` untuk mendapatkan Ctrl+C/X/V DN juga.

### Dalam baris input dialog dan pada baris arahan

| Untuk | Tekan                                                                                                  |
|-------|--------------------------------------------------------------------------------------------------------|
| Salin | Ctrl+Ins: menyalin pemilihan, atau seluruh baris jika tiada yang dipilih. Ctrl+C menyalin pemilihan.   |
| Potong | Shift+Del                                                                                             |
| Tampal | Shift+Ins atau Ctrl+V                                                                                 |

Untuk memilih teks dalam baris, tahan Shift dan gerakkan kursor, atau seret dengan tetikus.

Pada baris arahan di bawah panel, **Ctrl+E dan Ctrl+X bergerak ke belakang dan ke hadapan melalui sejarah arahan**,
jadi Ctrl+X tidak memotong di situ.

### Dalam konsol (Ctrl+O)

Pilih teks dengan menyeret tetikus, atau klik dua kali pada sesuatu perkataan. Kemudian:

| Untuk  | Tekan                                                                         |
|--------|-------------------------------------------------------------------------------|
| Salin  | Ctrl+Ins, atau Ctrl+C apabila tiada program berjalan                          |
| Tampal | Kekunci tampal terminal anda sendiri (biasanya Ctrl+Shift+V), atau klik tengah |

Apabila program berjalan di konsol, Ctrl+C dihantar kepada program itu (biasanya untuk menghentikannya), seperti yang
anda jangkakan. Teks yang anda tampal juga dihantar kepada program yang sedang berjalan.

### Cara lain untuk menyalin

- **Kalkulator**: butang *Salin* (Klasik) dan *Kalkulator > Salin* (setiap rupa) meletakkan hasilnya pada papan
  keratan.
- **Penangkap skrin** (Alt+Shift+Ins): gerakkan dan saizkan kawasan dengan anak panah dan Shift+anak panah, kemudian
  tekan Enter untuk menyalin bahagian skrin itu sebagai teks -- atau seret kawasan itu dengan tetikus, dan ia disalin
  apabila anda melepaskannya. Esc atau klik kanan keluar tanpa menyalin.
- **Jumlah lajur** (Alt+Ins dalam editor, dengan blok menegak dihidupkan): menjumlahkan nombor dalam lajur bertanda
  dan meletakkan jumlahnya pada papan keratan.

## Tetikus dan pemilihan utama

Pada Linux sebenarnya terdapat dua papan keratan:

- **papan keratan**, diisi oleh Salin dan dibaca oleh Tampal;
- **pemilihan utama**, diisi hanya dengan memilih teks dan ditampal dengan butang tengah tetikus.

Navigator mengikut konvensyen yang sama. Apabila anda menyeret pada teks dalam editor, konsol atau baris input, ia
menjadi pemilihan utama, dan **klik tengah** menampal pemilihan utama. **Klik dua kali** memilih satu perkataan.

Oleh kerana Navigator menggunakan tetikus sendiri, pemilihan tetikus terminal anda sendiri tidak dapat dicapai semasa
Navigator berjalan. Untuk menggunakannya juga (untuk memilih teks dengan cara terminal, atau untuk mencapai menu klik
kanannya), **tahan Shift** semasa menyeret atau mengklik. Itu berfungsi dalam kebanyakan terminal.

## Tampal terminal anda sendiri

Terminal anda mempunyai kekunci tampalnya sendiri, biasanya **Ctrl+Shift+V**, dan item Tampal dalam menunya. Tampal
itu dilakukan oleh terminal: ia menaip papan keratan desktop ke dalam Navigator seolah-olah anda menaipnya. Ia
berfungsi walau apa pun tetapan Navigator dan sama ada alat papan keratan dipasang atau tidak.

Inilah sebabnya menampal teks yang disalin dalam program lain boleh berfungsi dengan baik sedangkan menyalin *keluar
daripada* Navigator tidak: arah pertama ialah tugas terminal, arah kedua tugas Navigator.

## Tetapan "Guna papan keratan sistem"

**Pilihan > Konfigurasi > Tetapan Sistem > Guna papan keratan sistem**

- **Hidup** (lalai): Salin meletakkan teks pada papan keratan desktop anda, supaya program lain boleh menampalnya,
  dan Tampal membaca papan keratan desktop.
- **Mati**: Navigator menyimpan papan keratan peribadinya sendiri, seperti DOS Navigator. Tiada yang anda salin
  keluar daripada Navigator. Tampal terminal anda sendiri (Ctrl+Shift+V) masih membawa masuk apa sahaja yang dipegang
  papan keratan desktop.

Navigator sentiasa menyimpan salinannya sendiri bagi perkara terakhir yang anda salin, walau bagaimana ini
ditetapkan.

## Catatan terminal

Sesetengah terminal menyimpan kekunci untuk dirinya sendiri sebelum Navigator sempat melihatnya, dan ia berbeza dalam
sama ada ia membenarkan program menggunakan papan keratan.

| Terminal                                  | Diambil untuk dirinya sendiri                 | Membenarkan Navigator menggunakan papan keratan | Apa yang perlu dilakukan                       |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Salin: ya. Tampal: bertanya anda dahulu | Nyahikat kekunci (di bawah)              |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (tidak boleh diubah)      | Tidak                            | Pasang alat papan keratan; gunakan Ctrl+C/X/V |
| **PyCharm dan terminal JetBrains lain**   | –                                             | Tidak                            | Pasang alat papan keratan                |

### Ghostty

Secara lalai Ghostty menggunakan **Ctrl+Ins** untuk menyalin pemilihannya sendiri dan **Shift+Ins** untuk menampal
pemilihan utama, jadi kekunci itu tidak pernah sampai kepada Navigator. Ia juga menggunakan Shift+PgUp, Shift+PgDn,
Shift+Home dan Shift+End untuk menatal, yang diperlukan editor untuk menanda teks. Tambahkan ini pada fail konfigurasi
Ghostty dan mulakan semula Ghostty (tutup setiap tetingkap; tab baharu tidak mencukupi):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Anda masih boleh menyalin dan menampal dalam Ghostty sendiri dengan Ctrl+Shift+C dan Ctrl+Shift+V.

Ghostty meminta kebenaran sebelum program boleh *membaca* papan keratan. Jika anda tidak memasang alat papan keratan,
Navigator tidak menunggu jawapan anda dan menampal salinan terakhirnya sendiri. Untuk membenarkan Navigator membaca
papan keratan tanpa bertanya, tambahkan:

```
clipboard-read = allow
```

Untuk melihat kekunci yang diikat Ghostty, jalankan `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Terminal ini semuanya dibina atas pustaka yang sama (VTE), yang mengendalikan **Ctrl+Ins** (salin) dan **Shift+Ins**
(tampal pemilihan utama) sendiri. Tiada tetapan untuk mengembalikan kekunci ini, jadi gunakan **Ctrl+C / Ctrl+X /
Ctrl+V** (atau Ctrl+Alt+C / X / V) sebagai gantinya.

Ia juga mengabaikan permintaan program untuk menggunakan papan keratan, jadi **alat papan keratan diperlukan** untuk
menyalin keluar daripada Navigator.

Dalam **xfce4-terminal**, buka juga *Edit > Preferences > Advanced* dan hidupkan **Disable all menu access keys** dan
**Disable menu shortcut key**. Jika tidak, terminal membuka menunya sendiri pada Alt+E, Alt+F, Alt+V, Alt+T, Alt+B,
Alt+H dan F10, yang digunakan Navigator. Ini tiada kaitan dengan papan keratan, tetapi ia perkara seterusnya yang akan
anda hadapi.

### PyCharm dan IDE JetBrains lain

Terminal terbina dalam mengabaikan permintaan program untuk menggunakan papan keratan, jadi pasang alat papan keratan.
Dengan *Guna papan keratan sistem* dimatikan, menyalin dan menampal dalam Navigator berfungsi tanpanya.

## Tanpa alat papan keratan

Navigator masih berfungsi tanpa alat papan keratan dipasang:

- Salin dan tampal **dalam Navigator** berfungsi. Apabila papan keratan desktop tidak dapat dibaca, Navigator
  menampal salinan terakhirnya sendiri. Kali pertama ini berlaku, satu mesej mencadangkan agar alat papan keratan
  dipasang.
- Menyalin **keluar daripada Navigator** ke program lain hanya berfungsi jika terminal anda menerima permintaan itu
  (Ghostty menerimanya; xfce4-terminal, GNOME Terminal dan PyCharm tidak).
- Menampal **ke dalam Navigator** daripada program lain sentiasa berfungsi dengan kekunci tampal terminal anda sendiri
  (Ctrl+Shift+V).

Masalahnya ialah Tampal Navigator kemudian mungkin menampal apa yang *terakhir anda salin dalam Navigator*, bukan apa
yang anda salin dalam program lain sejak itu.

## Pada pelayan jauh melalui ssh

Apabila anda menjalankan Navigator pada mesin lain melalui ssh, Navigator berjalan *di sana*, tetapi papan keratan yang
anda mahu berada pada komputer *anda*. Alat papan keratan pada pelayan tidak dapat membantu dengan sendirinya: pelayan
tidak mempunyai desktop, jadi `xclip` di sana tidak mempunyai tempat untuk meletakkan teks. Terdapat tiga cara untuk
merapatkan jurang itu, dan anda boleh menggunakan lebih daripada satu.

**Menyalin dan menampal dalam Navigator sentiasa berfungsi**, apa pun yang anda sediakan. Apabila papan keratan pada
komputer anda tidak dapat dicapai, Navigator menampal salinan terakhirnya sendiri.

### Menampal masuk: kekunci tampal terminal anda

Tampal terminal anda sendiri (biasanya **Ctrl+Shift+V**, atau menunya) menaip papan keratan setempat anda ke dalam
sesi ssh. Ia tidak memerlukan persediaan dan cara paling pantas untuk membawa masuk teks dari komputer anda, kerana
tiada apa yang perlu pergi balik untuk mengambilnya. Kekunci Tampal Navigator sendiri hanya diperlukan untuk teks yang
anda salin dalam Navigator.

### Menyalin keluar: terminal anda (OSC 52)

Navigator meminta terminal setempat anda meletakkan teks yang disalin pada papan keratan anda, menggunakan ciri
terminal yang dipanggil OSC 52. Permintaan itu bergerak melalui sambungan ssh seperti output lain, jadi ia tidak
memerlukan apa-apa pada pelayan. Sama ada ia berfungsi bergantung pada terminal **setempat** anda:

| Terminal                                  | Salin keluar                                     |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Berfungsi                                        |
| kitty                                     | Berfungsi (`clipboard_control` mesti membenarkan `write-clipboard`, seperti secara lalai) |
| Alacritty                                 | Berfungsi (`osc52` dalam `[terminal]` tidak boleh `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Tidak disokong; gunakan pemajuan X11 (di bawah)  |
| PyCharm dan terminal JetBrains lain       | Tidak disokong                                   |

Untuk menguji terminal anda tanpa Navigator, jalankan ini pada pelayan dan kemudian tampal pada komputer anda:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Jika `hello` sampai, menyalin keluar daripada Navigator juga berfungsi. Jika tidak, terminal anda mengabaikan OSC 52.

OSC 52 juga boleh *membaca* papan keratan, tetapi kebanyakan terminal menolak atau bertanya anda dahulu, jadi untuk
menampal masuk, gunakan kekunci tampal terminal.

### Kedua-dua arah: pemajuan X11

ssh boleh membawa sambungan X11 dari pelayan kembali ke komputer anda. Pelayan kemudian mendapat `DISPLAY` yang menuju
ke desktop anda, dan alat papan keratan Navigator pada pelayan mencapai papan keratan **anda**, untuk menyalin dan
menampal, apa pun yang disokong terminal anda.

Anda memerlukan:

- **Pada komputer anda**: pelayan X. Mana-mana desktop X11 mempunyainya; pada Wayland, XWayland melakukan tugas itu
  dan berkongsi papan keratan dengan program Wayland.
- **Pada pelayan**: `xclip` (atau `xsel`) dan `xauth` (`sudo apt install xclip xauth`, atau `sudo dnf install xclip
  xorg-x11-xauth`), dan `X11Forwarding yes` dalam `/etc/ssh/sshd_config`, yang ditetapkan kebanyakan distribusi.
  Semak dengan `sudo sshd -T | grep -i x11forwarding`.

Kemudian sambung dengan **`-Y`**:

```sh
ssh -Y user@server
```

Kali pertama, anda mungkin melihat `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Itu tidak
berbahaya: `xauth` mencipta fail itu dan mesej tidak muncul lagi. Untuk menyemak bahawa ia berfungsi:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Mulakan Navigator daripada sesi yang sama, dengan *Guna papan keratan sistem* dihidupkan. Untuk memajukan X11 setiap
kali anda menyambung ke pelayan itu, tambahkan ini pada `~/.ssh/config` pada komputer anda:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Perkara yang perlu diketahui:

- **Keselamatan.** `-Y` mempercayai pelayan dengan sesi X anda: program padanya, atau sesiapa yang mempunyai root di
  sana, boleh membaca ketukan kekunci, skrin dan papan keratan anda semasa anda bersambung. Gunakannya hanya dengan
  pelayan yang anda percayai. `-X` biasa menyekat pelayan, tetapi sekatan itu juga boleh menghalang `xclip` membaca
  papan keratan anda, jadi menampal mungkin tidak berfungsi.
- **Menampal mempunyai sedikit kelewatan.** Setiap tampal Navigator memulakan `xclip` pada pelayan, yang mengambil
  papan keratan anda melalui rangkaian. Beberapa ratus milisaat adalah biasa melalui internet. Kekunci tampal terminal
  anda mengelakkan pusingan itu. Jika pengambilan mengambil masa lebih daripada 2 saat, Navigator menyerah dan menampal
  salinan terakhirnya sendiri.
- **Salinan boleh hilang apabila anda memutuskan sambungan.** `xclip` terus menyediakan teks yang disalin dari
  pelayan, jadi tampalkannya di suatu tempat pada komputer anda sebelum anda log keluar jika anda memerlukannya
  selepas itu.

### Dalam tmux atau screen

Dalam **tmux**, biarkan tmux meneruskan permintaan salin OSC 52 kepada terminal anda dengan menambah ini pada
`~/.tmux.conf`:

```
set -g set-clipboard on
```

Pemajuan X11 berfungsi dalam tmux selagi sesi tmux dimulakan daripada sesi ssh dengan pemajuan. Sesi yang dicipta
lebih awal, atau disambung semula daripada sambungan baharu, mengekalkan `DISPLAY` lama. Jalankan `export
DISPLAY=...` dengan nilai baharu di sana, atau mulakan Navigator dalam tetingkap tmux baharu.

Jika terminal mencetak sampah apabila anda menyalin, anda boleh mematikan laluan terminal dengan memulakan Navigator
dengan `NAVKIT_CLIPBOARD=off nav`.

## Penyelesaian masalah

**Salin tidak berbuat apa-apa, atau teks tidak sampai ke program lain.**
Tiada alat papan keratan dipasang, dan terminal anda mengabaikan permintaan Navigator. Pasang `xclip` atau
`wl-clipboard` (lihat [Mula pantas](#mula-pantas)).

**Tampal menampal teks lama, bukan apa yang baru saya salin dalam program lain.**
Navigator tidak dapat membaca papan keratan desktop dan menggunakan salinan terakhirnya sendiri. Pasang alat papan
keratan. Dalam Ghostty anda juga boleh menetapkan `clipboard-read = allow`. Sementara itu, gunakan kekunci tampal
terminal anda (Ctrl+Shift+V).

**Shift+Ins menampal sesuatu yang berbeza daripada Ctrl+V.**
Terminal anda menangkap Shift+Ins dan menampal *pemilihan utama* (teks terakhir yang anda serlahkan di mana-mana)
sebagai ganti papan keratan. Dalam Ghostty, nyahikatnya seperti yang ditunjukkan di atas. Dalam xfce4-terminal dan
GNOME Terminal, gunakan Ctrl+V.

**Sesuatu kekunci langsung tidak berbuat apa-apa.**
Terminal atau desktop anda mungkin menyimpan kekunci itu. Daripada checkout sumber Navigator anda boleh melihat apa
yang sebenarnya sampai:

```sh
./venv/bin/python tools/keyprobe.py
```

Tekan kekunci itu. Jika tiada apa dicetak, terminal menyimpannya. Tekan `q` dua kali untuk keluar. Gunakan salah satu
kekunci lain yang disenaraikan di atas, atau ikat kekunci anda sendiri (bahagian seterusnya).

**Melalui ssh, teks yang disalin tidak pernah sampai ke komputer saya.**
Pelayan tidak mempunyai desktop, dan terminal setempat anda mengabaikan OSC 52. Gunakan pemajuan X11 (`ssh -Y`), atau
terminal yang menyokong OSC 52; lihat [Pada pelayan jauh melalui ssh](#pada-pelayan-jauh-melalui-ssh).

**Melalui ssh, menampal mengambil sedikit masa.**
Dengan pemajuan X11, setiap tampal mengambil papan keratan anda melalui rangkaian. Gunakan kekunci tampal terminal
anda (Ctrl+Shift+V) untuk teks dari komputer anda; ia tidak memerlukan pusingan itu.

**Ia berfungsi dalam satu terminal dan tidak dalam yang lain.**
Itu dijangka. Semak terminal itu dalam [Catatan terminal](#catatan-terminal).

## Mengubah kekunci

Setiap kekunci boleh anda ubah dalam **Pilihan > Konfigurasi > Kekunci pintas**, atau dalam
`~/.config/navigator/keybindings.ini`. Satu arahan boleh mempunyai beberapa kekunci, dipisahkan oleh koma:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Satu kekunci hanya boleh dimiliki satu arahan di tempat yang sama. Untuk memberikan Ctrl+C kepada sesuatu yang lain
dalam editor, ambil dahulu daripada `clipboard_copy`.

Navigator menulis fail itu dengan semua nilai lalainya apabila ia mula-mula bermula, dan mengekalkan apa yang ditulis
di sana. Jika fail anda lebih lama daripada perubahan pada nilai lalai, ia mengekalkan kekunci lama anda. Pilih arahan
dalam dialog Kekunci pintas dan tekan **Lalai** untuk mengambil yang baharu.
