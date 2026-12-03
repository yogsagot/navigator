# Makro

Navigator memiliki dua jenis makro: tombol yang Anda rekam dan putar ulang di mana saja, dan makro yang ditulis
dalam berkas untuk penyunting.

## Makro tombol

Makro tombol adalah rekaman dari apa yang Anda ketik. Ada sembilan, bernomor 1 sampai 9, dan semuanya disimpan dari
satu sesi ke sesi berikutnya.

| Tombol | Fungsinya |
|---|---|
| `Ctrl+J` `R` `1` sampai `9` | Mulai merekam ke makro itu |
| `Ctrl+J` `R` dan angka apa pun, selama merekam | Berhenti merekam |
| `Ctrl+J` `1` sampai `9` | Putar makro itu |

Tekan tombol-tombol itu satu per satu: `Ctrl+J`, lalu `R`, lalu angkanya. Selama sebuah makro sedang direkam,
`>MACRO<` ditampilkan di samping jam.

Semua yang Anda ketik direkam, begitu juga yang Anda tempel, di jendela atau kotak dialog mana pun. Perekaman tidak
dapat dimulai atau dihentikan selama sebuah kotak dialog terbuka, jadi buka kotak itu setelah Anda mulai dan tutup
sebelum Anda berhenti.

Selama sebuah program berjalan di konsol atau di jendela perintah, `Ctrl+J` diteruskan ke program itu.

## Makro penyunting

Makro penyunting adalah daftar perintah penyunting yang diberi nama. `Ctrl+J` `0` di [penyunting](editor.md)
menampilkan daftar makro untuk berkas yang sedang disunting dan memutar makro yang Anda pilih.

Makro-makro itu ada di `macros.ini`, yang dibuka oleh *Opsi > Konfigurasi > Edit berkas makro*. Sebuah bagian
menyebutkan berkas-berkas yang menjadi sasaran makronya, dengan masker yang dipisahkan oleh `;`. Bagian `[*]` berlaku
untuk setiap berkas.

```ini
[*]
MACRO Date and time
  InsertDate
  PRINT ' '
  InsertTime
ENDMACRO

[*.c;*.h]
MACRO Block
  PRINT '{'^M'}'
  MoveUp
ENDMACRO
```

Setiap baris makro adalah salah satu dari berikut ini:

| Baris | Fungsinya |
|---|---|
| `PRINT 'text', n` | Mengetikkan teks, sebanyak `n` kali; `n` boleh dihilangkan |
| `GOTOXY x, y` | Memindahkan kursor ke kolom `x` pada baris `y`, keduanya dihitung dari 0 |
| `GOTOX x`, `GOTOY y` | Pindah ke kolomnya saja, atau ke barisnya saja |
| `MARK n`, `GOTO n` | Memasang penanda `n`, dari 1 sampai 9, atau pergi ke penanda itu |
| `Command, n` | Menjalankan perintah penyunting, sebanyak `n` kali |

Dalam `PRINT`, teks ditulis di antara tanda kutip tunggal, dan `''` di dalamnya adalah tanda kutip. Di luar tanda
kutip, `^M` adalah karakter kendali, di sini `Enter`, dan `#13` adalah karakter yang diberikan dengan kodenya.

Sebuah perintah ditulis dengan nama yang diberikan DOS Navigator, seperti `WordLeft`, `MoveUp` atau `DelChar`, atau
dengan namanya di `keybindings.ini`, seperti `word_left`. Nama yang tidak dikenal dilewati, dan Anda diberi tahu
nama mana.

Baris yang diawali `;` adalah komentar.
