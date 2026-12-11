# Klien IRC

![Jendela sebuah jaringan IRC: tab untuk statusnya, untuk setiap kanal dan setiap obrolan pribadi, baris-baris kanal dengan anggotanya di samping, dan baris untuk mengetik](shots/irc-channel.svg)

Klien IRC mengobrol di IRC seperti mIRC: satu jendela untuk setiap jaringan, dengan tab untuk status jaringan dan satu tab
untuk setiap kanal dan setiap percakapan pribadi (*query*). Anggota kanal didaftar di samping baris-barisnya, dan apa yang
diketik di baris paling bawah diucapkan di tab yang tampil, atau dijalankan bila berupa `/command`.
*Utilitas > Plugin > Klien IRC* berisi:

| Entri | Fungsinya |
|---|---|
| *Sambungkan...* | Jaringan yang disimpan, atau server yang diketik (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) dengan nick yang akan dipakai |
| *Jaringan...* | Jaringan yang disimpan: server, nick, kata sandi, dan kanal yang dimasukinya |
| *Transfer* | Berkas yang diterima dan dikirim lewat DCC, sejauh mana masing-masing atau bagaimana berakhirnya |

Jaringan yang sudah terbuka dibawa ke depan, bukan dibuka lagi. Server yang diketik tanpa port dihubungi dengan TLS di 6697;
`+` di depan port meminta TLS di port itu, dan 6697 serta 7000 selalu memakainya.

## Jendela IRC

Tab ada di baris paling atas: status jaringan lebih dulu, lalu kanal dan obrolan pribadi sesuai urutan dibukanya. Tab yang berisi
sesuatu yang baru diberi tanda; kanal yang tidak lagi dimasuki klien ditampilkan dalam kurung. Baris di bawah tab adalah topik
kanal, atau pada status, server dan lag-nya.

| Tombol | Fungsinya |
|---|---|
| `Enter` | Mengucapkan apa yang diketik, atau menjalankan `/command` |
| `Up`, `Down` | Apa yang pernah diketik di tab ini |
| `Tab` | Melengkapi kata sebelum kursor: nick (yang terakhir bicara lebih dulu; di awal baris diikuti `: `), `#channel`, atau `/command`. `Tab` lagi menawarkan yang berikutnya |
| `PgUp`, `PgDn` | Menggulir baris; saat digulir ke atas, yang datang dihitung di kanan bawah |
| `Ctrl+End` | Kembali ke baris terbaru |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Tab berikutnya, tab sebelumnya |
| `Alt+1`...`Alt+9` | Tab bernomor itu |
| `Ctrl+W` | Menutup tab: kanal ditinggalkan, obrolan pribadi dilupakan; pada status, jendela ditutup |

Setiap tab menyimpan apa yang setengah diketik di dalamnya. Menu *IRC* jendela berisi *Masuk kanal...*, *Buka obrolan
pribadi...*, *Nick...*, *Pergi*, *Daftar kanal*, tab-tab, *Obrolan pribadi* dan *Whois nick* untuk nick di bawah kursor daftar,
*Sambung ulang*, *Putuskan*, dan *Tutup*; `Enter` pada nick di daftar membuka obrolan pribadi dengannya. Menutup jendela yang
tersambung bertanya dulu, lalu meninggalkan jaringan dengan pesan keluar.

Baris yang tidak diawali `/` diucapkan ke tab. Perintah-perintah berikut milik klien sendiri; perintah lain dikirim ke server
seperti diketik (`/knock #channel` menjadi `KNOCK #channel`), dan `//text` mengucapkan teksnya, garis miring juga.

| Perintah | Fungsinya |
|---|---|
| `/join #channel [key]` | Masuk kanal (`#` boleh dihilangkan); beberapa sekaligus dengan koma |
| `/part [#channel] [reason]` | Meninggalkan kanal |
| `/msg nick text`, `/query nick [text]` | Bicara secara pribadi; `/query` membuka tabnya |
| `/me text` | Sebuah aksi: *\* me melambai* |
| `/notice target text`, `/ctcp nick command` | Notice, kueri CTCP (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Mengganti nick |
| `/topic [text]` | Menampilkan atau mengatur topik kanal |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Tendang, ban (nick dijadikan `nick!*@*`), keduanya |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Memberi atau mencabut `@` dan `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Mode; undangan |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Siapa seseorang; siapa yang ada di kanal; kanal-kanal server |
| `/away [text]`, `/back` | Pergi dengan pesan, dan kembali |
| `/dcc send nick [file]`, `/dcc chat nick` | Berkas dikirim, obrolan ditawarkan (lihat *DCC* di bawah) |
| `/clear`, `/close` | Mengosongkan tab (di sini, bukan lognya); menutupnya |
| `/quit [reason]` | Meninggalkan jaringan; jendela tetap ada |
| `/raw line` | Mengirim baris ke server apa adanya |

Huruf tebal dan warna yang dikirim orang lain ditampilkan seperti mIRC menampilkannya (pengaturan *Tampilkan warna mIRC*
mematikannya). Untuk mengirimnya, ketik `%B` untuk tebal, `%C` dan nomor warna untuk warna (`%C4red`), `%I` miring, `%U`
garis bawah, `%R` terbalik, `%O` untuk mengakhiri semuanya, dan `%%` untuk tanda persen: `Ctrl+B` dan `Ctrl+K` adalah tombol
Navigator sendiri.

Baris yang menyebut nick, atau salah satu *Kata sorotan*, adalah sorotan: baris itu digambar sebagai sorotan, tabnya diberi tanda,
bel terminal berbunyi, dan selama terminal tidak di depan, notifikasi desktop memberitahukannya. Pesan pribadi juga dihitung
sebagai sorotan.

## Jaringan

*Jaringan...* mendaftar jaringan yang disimpan, di `networks.toml` dalam direktori data plugin
(`~/.local/share/navigator/plugin-data/irc/`). *Tambah...* dan *Edit...* membuka satu jaringan:

- *Server*: dicoba bergiliran, dipisahkan koma, ditulis seperti yang diterima *Sambungkan...*.
- *Nick* dan *Nick cadangan*: nick yang dipakai, dan yang dicoba bila nick itu sudah dipakai orang (lalu nick dengan tambahan
  `_`). Bila kosong, nick-nya adalah nick dari pengaturan *Nick*.
- *Nama pengguna*, *Nama asli*: apa yang ditampilkan `WHOIS`.
- *SASL*: masuk ke layanan jaringan sebelum memasuki apa pun -- *PLAIN* dengan *Akun* (bila tidak, nick) dan kata sandinya,
  atau *EXTERNAL* dengan *Sertifikat* klien (berkas PEM beserta kuncinya, yang juga diperlihatkan oleh TLS).
- *Kata sandi server*, *Kata sandi SASL*, dan *Kata sandi NickServ*: disimpan di keyring desktop, tidak pernah di berkas. Tanpa
  keyring tidak ada yang disimpan, dan kata sandi SASL dan NickServ ditanyakan saat jaringan disambungkan.
- *Masuk otomatis*: kanal yang dimasuki setelah tersambung, dipisahkan koma; `#channel key` untuk kanal berkunci.
- *Perintah*: diketik setelah tersambung, sebelum memasuki kanal: `/mode me +x; /msg HostServ ON`, dipisahkan `;`.
- *Identifikasi ke NickServ*: `IDENTIFY` dikirim ke NickServ setelah tersambung, untuk jaringan tanpa SASL.
- *Sambungkan saat mulai*: disambungkan saat Navigator mulai (bila pengaturan *Sambungkan saat mulai* aktif).

Sambungan yang putus dibuat lagi, setelah jeda yang makin panjang setiap kali, dan kanal yang tadinya dimasuki dimasuki lagi.
Server yang diam selama dua menit ditanya apakah masih ada; diam dua menit lagi, server ditinggalkan dan disambungkan ulang.
Yang dikirim keluar sesuai kecepatan server, sehingga tempelan panjang tidak dianggap flooding.

*Opsi > Simpan desktop* menyimpan jendela setiap jaringan beserta tab-tabnya: memuat desktop menyambung lagi dan memasuki
kanal-kanal lagi.

## Log

Baris setiap tab ditulis ke `logs/NETWORK/TAB/YYYY-MM-DD.log` di direktori data plugin, sebagai teks biasa satu baris per
pesan -- `12:00:05 <ada> morning all` -- yang dapat ditampilkan `F3`. Saat sebuah tab dibuka lagi, baris-baris terakhirnya
dibaca kembali dari lognya, di atas baris *Baris dari log*. *Log tiap tab* mematikan log.

## DCC

DCC mengirim berkas, dan mengobrol, langsung antara dua klien, tanpa server.

- Berkas yang ditawarkan ditanyakan, beserta nama dan ukurannya. Bila diterima, berkas masuk ke *Direktori unduhan* -- bila tidak
  ada, direktori unduhan desktop, bila tidak ada juga, `downloads` di direktori data plugin --, dengan nama lain bila sudah ada
  berkas bernama sama; bila ada berkas bernama sama yang lebih pendek, sisanya yang diminta.
- `/dcc send nick file`, atau *Kirim lewat IRC DCC...* pada berkas di menu klik kanan panel, menawarkan berkas;
  `/dcc send nick` saja menanyakan berkas yang mana, dengan berkas di bawah kursor panel ditawarkan lebih dulu.
- `/dcc chat nick`, atau obrolan yang ditawarkan dan diterima, membuka tab bernama `=nick`, tempat apa yang diketik langsung
  sampai kepadanya.
- *Transfer* mendaftar setiap transfer: diterima (`<-`) atau dikirim (`->`), berapa banyak, seberapa cepat, atau bagaimana
  berakhirnya. `Del` membatalkan yang di bawah kursor.

Di belakang router, klien lain harus dapat menjangkau klien ini: atur *Port DCC* (`5000-5010`) dan teruskan ke komputer ini,
dan *Alamat DCC* ke alamat yang terlihat dari luar.

## Pengaturan

*Opsi > Pengaturan > Klien IRC* berisi *Nick* dan *Nama asli* bawaan, *Pesan keluar*, *Kata sorotan* (dipisahkan koma), cara
waktu setiap baris ditampilkan (*Format waktu*, seperti `%H:%M`; kosong berarti tidak ada), berapa baris yang disimpan setiap
tab, dan sakelar: *Tampilkan warna mIRC*, *Bunyi saat disorot*, *Notifikasi saat disorot*, *Log tiap tab*, dan *Sambungkan saat
mulai*; serta *Direktori unduhan*, *Port DCC*, dan *Alamat DCC* untuk DCC.
