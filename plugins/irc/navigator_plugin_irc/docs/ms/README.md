# Klien IRC

![Tetingkap sebuah rangkaian IRC: tab untuk statusnya, untuk setiap saluran dan setiap sembang peribadi, baris-baris saluran dengan ahlinya di sebelah, dan baris untuk menaip](shots/irc-channel.svg)

Klien IRC bersembang di IRC seperti mIRC: satu tetingkap untuk setiap rangkaian, dengan tab untuk status rangkaian dan satu tab
untuk setiap saluran dan setiap perbualan peribadi (*query*). Ahli saluran disenaraikan di sebelah baris-barisnya, dan apa yang
ditaip pada baris paling bawah diucapkan dalam tab yang ditunjukkan, atau dijalankan jika ia `/command`.
*Utiliti > Pemalam > Klien IRC* mengandungi:

| Entri | Fungsinya |
|---|---|
| *Sambungkan...* | Rangkaian yang disimpan, atau pelayan yang ditaip (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) dengan nick yang hendak digunakan |
| *Rangkaian...* | Rangkaian yang disimpan: pelayan, nick, kata laluan dan saluran yang disertainya |
| *Pemindahan* | Fail yang diterima dan dihantar melalui DCC, sejauh mana setiap satu atau bagaimana ia berakhir |

Rangkaian yang sudah terbuka dibawa ke hadapan, bukan dibuka semula. Pelayan yang ditaip tanpa port dihubungi dengan TLS pada 6697;
`+` sebelum port meminta TLS pada port itu, dan 6697 serta 7000 sentiasa menggunakannya.

## Tetingkap IRC

Tab berada pada baris paling atas: status rangkaian dahulu, kemudian saluran dan sembang peribadi mengikut urutan ia dibuka. Tab
yang ada sesuatu yang baharu ditanda; saluran yang klien tidak lagi sertai ditunjukkan dalam kurungan. Baris di bawah tab ialah
topik saluran, atau pada status, pelayan dan lagnya.

| Kekunci | Fungsinya |
|---|---|
| `Enter` | Ucapkan apa yang ditaip, atau jalankan `/command` |
| `Up`, `Down` | Apa yang pernah ditaip dalam tab ini |
| `Tab` | Lengkapkan perkataan sebelum kursor: nick (yang terakhir bercakap dahulu; di awal baris diikuti `: `), `#channel` atau `/command`. `Tab` sekali lagi menawarkan yang seterusnya |
| `PgUp`, `PgDn` | Tatal baris; semasa ditatal ke atas, apa yang tiba dikira di kanan bawah |
| `Ctrl+End` | Kembali ke baris terbaharu |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Tab seterusnya, tab sebelumnya |
| `Alt+1`...`Alt+9` | Tab bernombor itu |
| `Ctrl+W` | Tutup tab: saluran ditinggalkan, sembang peribadi dilupakan; pada status, tetingkap ditutup |

Setiap tab menyimpan apa yang separuh ditaip di dalamnya. Menu *IRC* tetingkap mengandungi *Sertai...*, *Buka sembang
peribadi...*, *Nick...*, *Tidak hadir*, *Senarai saluran*, tab-tab, *Sembang peribadi* dan *Whois nick* untuk nick di bawah kursor
senarai, *Sambung semula*, *Putuskan* dan *Tutup*; `Enter` pada nick dalam senarai membuka sembang peribadi dengannya. Menutup
tetingkap yang bersambung bertanya dahulu, kemudian meninggalkan rangkaian dengan mesej keluar.

Baris yang tidak bermula dengan `/` diucapkan kepada tab. Arahan berikut milik klien sendiri; arahan lain dihantar kepada pelayan
seperti yang ditaip (`/knock #channel` ialah `KNOCK #channel`), dan `//text` mengucapkan teks itu, termasuk garis condongnya.

| Arahan | Fungsinya |
|---|---|
| `/join #channel [key]` | Sertai saluran (`#` boleh ditinggalkan); beberapa sekali gus dengan koma |
| `/part [#channel] [reason]` | Tinggalkan saluran |
| `/msg nick text`, `/query nick [text]` | Bercakap secara peribadi; `/query` membuka tabnya |
| `/me text` | Satu aksi: *\* me melambai* |
| `/notice target text`, `/ctcp nick command` | Notis, pertanyaan CTCP (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Tukar nick |
| `/topic [text]` | Tunjuk atau tetapkan topik saluran |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Tendang, sekat (nick dijadikan `nick!*@*`), kedua-duanya |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Beri atau tarik balik `@` dan `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Mod; jemputan |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Siapa seseorang; siapa dalam saluran; saluran-saluran pelayan |
| `/away [text]`, `/back` | Tidak hadir dengan mesej, dan kembali |
| `/dcc send nick [file]`, `/dcc chat nick` | Fail dihantar, sembang ditawarkan (lihat *DCC* di bawah) |
| `/clear`, `/close` | Kosongkan tab (di sini, bukan lognya); tutupnya |
| `/quit [reason]` | Tinggalkan rangkaian; tetingkap kekal |
| `/raw line` | Hantar baris kepada pelayan sebagaimana adanya |

Huruf tebal dan warna yang dihantar orang lain ditunjukkan seperti mIRC menunjukkannya (tetapan *Papar warna mIRC* mematikannya).
Untuk menghantarnya, taip `%B` untuk tebal, `%C` dan nombor warna untuk warna (`%C4red`), `%I` condong, `%U` garis bawah, `%R`
songsang, `%O` untuk menamatkan semuanya, dan `%%` untuk tanda peratus: `Ctrl+B` dan `Ctrl+K` ialah kekunci Navigator sendiri.

Baris yang menyebut nick, atau salah satu *Perkataan sorotan*, ialah sorotan: ia dilukis sebagai sorotan, tabnya ditanda, loceng
terminal berbunyi, dan semasa terminal tidak di hadapan, pemberitahuan desktop memaklumkannya. Mesej peribadi juga dikira sebagai
sorotan.

## Rangkaian

*Rangkaian...* menyenaraikan rangkaian yang disimpan, dalam `networks.toml` di direktori data pemalam
(`~/.local/share/navigator/plugin-data/irc/`). *Tambah...* dan *Sunting...* membuka satu rangkaian:

- *Pelayan*: dicuba bergilir-gilir, dipisahkan dengan koma, ditulis seperti yang diterima *Sambungkan...*.
- *Nick* dan *Nick gantian*: nick yang digunakan, dan yang dicuba apabila nick itu sudah diambil (kemudian nick dengan tambahan
  `_`). Jika kosong, nick ialah nick daripada tetapan *Nick*.
- *Nama pengguna*, *Nama sebenar*: apa yang ditunjukkan `WHOIS`.
- *SASL*: log masuk ke perkhidmatan rangkaian sebelum menyertai apa-apa -- *PLAIN* dengan *Akaun* (jika tiada, nick) dan kata
  laluannya, atau *EXTERNAL* dengan *Sijil* klien (fail PEM bersama kuncinya, yang turut dikemukakan oleh TLS).
- *Kata laluan pelayan*, *Kata laluan SASL* dan *Kata laluan NickServ*: disimpan dalam keyring desktop, tidak pernah dalam fail.
  Tanpa keyring tiada apa yang disimpan, dan kata laluan SASL dan NickServ ditanya apabila rangkaian disambungkan.
- *Sertai automatik*: saluran yang disertai selepas bersambung, dipisahkan dengan koma; `#channel key` untuk saluran berkunci.
- *Arahan*: ditaip selepas bersambung, sebelum menyertai: `/mode me +x; /msg HostServ ON`, dipisahkan dengan `;`.
- *Identifikasi ke NickServ*: `IDENTIFY` dihantar kepada NickServ selepas bersambung, untuk rangkaian tanpa SASL.
- *Sambung semasa mula*: disambungkan apabila Navigator bermula (dengan tetapan *Sambung semasa mula* dihidupkan).

Sambungan yang terputus dibuat semula, selepas tempoh menunggu yang makin panjang setiap kali, dan saluran yang tadinya disertai
disertai semula. Pelayan yang senyap selama dua minit ditanya sama ada ia masih ada; senyap dua minit lagi, ia ditinggalkan dan
disambung semula. Apa yang dihantar keluar mengikut rentak pelayan, jadi tampalan panjang tidak dianggap sebagai flooding.

*Pilihan > Simpan desktop* menyimpan tetingkap setiap rangkaian dan tab-tabnya: memuatkan desktop menyambung semula dan menyertai
saluran-saluran semula.

## Log

Baris setiap tab ditulis ke `logs/NETWORK/TAB/YYYY-MM-DD.log` di direktori data pemalam, sebagai teks biasa satu baris setiap
mesej -- `12:00:05 <ada> morning all` -- yang boleh ditunjukkan oleh `F3`. Apabila tab dibuka semula, baris-baris terakhirnya
dibaca semula daripada lognya, di atas baris *Baris daripada log*. *Log setiap tab* mematikan log.

## DCC

DCC menghantar fail, dan bersembang, terus antara dua klien, tanpa pelayan.

- Fail yang ditawarkan ditanya, bersama nama dan saiznya. Jika diterima, ia masuk ke *Direktori muat turun* -- jika tiada,
  direktori muat turun desktop, jika tiada juga, `downloads` di direktori data pemalam --, dengan nama lain jika sudah ada fail
  bernama sama; jika ada fail bernama sama yang lebih pendek, bakinya yang diminta.
- `/dcc send nick file`, atau *Hantar melalui IRC DCC...* pada fail dalam menu klik kanan panel, menawarkan fail;
  `/dcc send nick` sahaja bertanya fail yang mana, dengan fail di bawah kursor panel ditawarkan dahulu.
- `/dcc chat nick`, atau sembang yang ditawarkan dan diterima, membuka tab bernama `=nick`, tempat apa yang ditaip terus sampai
  kepadanya.
- *Pemindahan* menyenaraikan setiap pemindahan: diterima (`<-`) atau dihantar (`->`), berapa banyak, berapa pantas, atau
  bagaimana ia berakhir. `Del` membatalkan yang di bawah kursor.

Di belakang penghala, klien lain perlu dapat mencapai klien ini: tetapkan *Port DCC* (`5000-5010`) dan majukan ke komputer ini,
dan *Alamat DCC* kepada alamat yang dilihat dari luar.

## Tetapan

*Pilihan > Tetapan > Klien IRC* mengandungi *Nick* dan *Nama sebenar* lalai, *Mesej keluar*, *Perkataan sorotan* (dipisahkan
dengan koma), cara masa setiap baris ditunjukkan (*Format waktu*, seperti `%H:%M`; kosong bermakna tiada), berapa baris yang
disimpan setiap tab, dan suis: *Papar warna mIRC*, *Bunyi apabila disorot*, *Pemberitahuan apabila disorot*, *Log setiap tab*
dan *Sambung semasa mula*; serta *Direktori muat turun*, *Port DCC* dan *Alamat DCC* untuk DCC.
