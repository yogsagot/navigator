# Surel

Plugin mail membuka berkas surel seperti Navigator membuka zip: `Enter` pada `.eml` (satu pesan) atau `.mbox` (kotak
surat berisi banyak pesan) masuk ke dalamnya. Lihat isinya dengan `F3`, dan salin lampiran ke panel lain dengan `F5`.
Tidak ada yang dapat diubah di dalamnya.

## Apa yang ada di dalam

`.mbox` berisi satu direktori untuk setiap pesan, dinomori sesuai urutannya di dalam berkas, dengan tanggal dan
subjeknya: `12 2026-12-01 Tagihan bulan November`. `.eml` berisi berkas yang sama secara langsung.

| Berkas | Apa itu |
|---|---|
| `message.txt` | Dari siapa dan kepada siapa, tanggal dan subjek, lalu teks pesan |
| `message.html` | Versi HTML pesan, bila ada (`F3` menampilkannya dalam bentuk tertata) |
| `message.eml` | Pesan sebagaimana adanya di dalam berkas, lengkap dengan semua header-nya |
| Setiap lampiran | Dengan namanya sendiri. Dua lampiran dengan nama yang sama diberi nomor (`data (2).csv`); lampiran tanpa nama disebut `attachment-N` |
| Pesan yang diteruskan | Sebagai `Subject.eml`, yang pada gilirannya juga dimasuki oleh `Enter` |

## Berkas surel lain

Berkas surel tanpa salah satu ekstensi ini -- `Inbox` milik Thunderbird, satu berkas dari Maildir -- dibuka dengan
`Ctrl+PgDn` (`Berkas > Arsip > Buka arsip`) padanya.

Kotak surat yang besar dibaca sekali saat dibuka, di bawah kotak yang dapat dihentikan dengan `Esc`.

## Pengaturan

`[plugin_mail] enter_opens_mail` di `navigator.ini` (awalnya aktif): bila dimatikan, `Enter` pada `.eml` atau `.mbox`
membukanya seperti berkas lain, di program surel Anda; `Ctrl+PgDn` tetap masuk ke dalamnya. Perubahan berlaku saat
Navigator dijalankan berikutnya.
