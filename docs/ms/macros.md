# Makro

Navigator mempunyai dua jenis makro: kekunci yang anda rakam dan mainkan semula di mana-mana, dan makro yang ditulis
dalam fail untuk editor.

## Makro kekunci

Makro kekunci ialah rakaman apa yang anda taip. Terdapat sembilan, bernombor 1 hingga 9, dan ia disimpan dari satu
sesi ke sesi berikutnya.

| Kekunci | Fungsinya |
|---|---|
| `Ctrl+J` `R` `1` hingga `9` | Mula merakam ke dalam makro itu |
| `Ctrl+J` `R` dan sebarang digit, semasa merakam | Berhenti merakam |
| `Ctrl+J` `1` hingga `9` | Mainkan makro itu |

Tekan kekunci satu demi satu: `Ctrl+J`, kemudian `R`, kemudian digit. Semasa makro dirakam, `>MACRO<` dipaparkan di
sebelah jam.

Semua yang anda taip dirakam, begitu juga yang anda tampal, dalam mana-mana tetingkap atau kotak dialog. Rakaman
tidak boleh dimulakan atau dihentikan semasa kotak dialog terbuka, jadi bukalah kotak itu selepas anda memulakan
rakaman dan tutupkannya sebelum anda menghentikannya.

Semasa program berjalan di konsol atau dalam tetingkap arahan, `Ctrl+J` dihantar kepada program itu.

## Makro editor

Makro editor ialah senarai arahan editor yang mempunyai nama. `Ctrl+J` `0` dalam [editor](editor.md) menyenaraikan
makro untuk fail yang sedang disunting dan memainkan makro yang anda pilih.

Makro berada dalam `macros.ini`, yang dibuka oleh *Pilihan > Konfigurasi > Sunting fail makro*. Satu seksyen
menamakan fail yang dimaksudkan oleh makronya, dengan topeng dipisahkan oleh `;`. Seksyen `[*]` untuk setiap fail.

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

Setiap baris makro ialah salah satu daripada ini:

| Baris | Fungsinya |
|---|---|
| `PRINT 'text', n` | Menaip teks itu, `n` kali; `n` boleh ditinggalkan |
| `GOTOXY x, y` | Menggerakkan kursor ke lajur `x` pada baris `y`, kedua-duanya dikira dari 0 |
| `GOTOX x`, `GOTOY y` | Bergerak ke lajur sahaja, atau ke baris sahaja |
| `MARK n`, `GOTO n` | Menetapkan penanda `n`, dari 1 hingga 9, atau pergi kepadanya |
| `Command, n` | Menjalankan arahan editor, `n` kali |

Dalam `PRINT`, teks ditulis dalam petikan tunggal, dan `''` di dalamnya ialah satu petikan. Di luar petikan `^M`
ialah aksara kawalan, di sini `Enter`, dan `#13` ialah aksara yang diberikan melalui kodnya.

Arahan ditulis dengan nama DOS Navigator untuknya, seperti `WordLeft`, `MoveUp` atau `DelChar`, atau dengan namanya
dalam `keybindings.ini`, seperti `word_left`. Nama yang tidak dikenali dilangkau, dan anda diberitahu yang mana
satu.

Baris yang bermula dengan `;` ialah komen.
