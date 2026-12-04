# Menu pengguna dan perkaitan fail

## Menu pengguna

`F2` membuka menu arahan anda sendiri. Navigator mencari fail bernama `.navigator-menu.ini` dalam direktori
panel dan dalam setiap direktori di atasnya; itulah menu *setempat*. Apabila tiada, ia menggunakan menu *global*,
`menu.ini` dalam direktori konfigurasi Navigator.

![Menu pengguna yang disertakan dengan Navigator: empat arahan dan lima submenu](shots/user-menu.svg)

Dalam menu, `F2` bertukar antara menu setempat dan menu global, dan `F4` membuka yang dipaparkan dalam editor.
*Pilihan > Definisi menu global* dan *Definisi menu setempat* juga menyuntingnya.

### Menulis menu

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` ialah satu item. Baris berinden di bawahnya ialah arahan tambahan untuk item yang sama.
- `[Name]` memulakan submenu, dan `[Name/Inner]` submenu di dalamnya.
- Baris yang hanya mengandungi `-` ialah pemisah.
- `~` sebelum huruf menjadikannya kekunci panas item. Kapsyen yang bermula dengan `F1` hingga `F12` dan ruang dipilih
  dengan kekunci itu.

Ini mewakili fail di bawah kursor dalam panel aktif:

| Anda tulis | Ia menjadi |
|---|---|
| `!` | Nama tanpa sambungannya |
| `.!` | Sambungan, dengan titiknya |
| `!.!` | Nama penuh |
| `!\` | Direktori, berakhir dengan `/` |
| `!/` | Direktori, tanpa `/` akhir |
| `!!` | Satu `!` |

Yang sama dengan `$` sebagai ganti `!` mewakili fail dalam panel satu lagi, jadi tulis `$$` untuk `$` anda sendiri. `%1` ialah fail yang menyenaraikan
nama bertanda panel aktif, dan `%2` nama bertanda panel satu lagi.

`%3` hingga `%9` ialah perkataan yang ditanya kepada anda apabila item dijalankan. Baris `<Title` memberi soalan itu
tajuk, dan `<=text` mengisi jawapan sebagai permulaan.

Nama dipetik untuk shell di mana perlu, jadi jangan letak tanda petik di sekelilingnya. Arahan dijalankan dalam
shell konsol, seolah-olah anda menaipnya.

## Perkaitan fail

Lima lagi fail dalam direktori konfigurasi menyatakan cara setiap jenis fail dikendalikan. Setiap satu mempunyai seksyen bagi setiap
topeng fail.

| Fail | Apa yang ditentukannya | Disunting dari |
|---|---|---|
| `extensions.ini` | Apa yang dijalankan `Enter` untuk fail | *Pilihan > Sunting fail sambungan* |
| `viewers.ini` | Apa yang dijalankan `F3` sebagai ganti pemapar | *Pilihan > Pemapar* |
| `editors.ini` | Apa yang dijalankan `F4` sebagai ganti editor | *Pilihan > Editor* |
| `quickrun.ini` | Apa yang dijalankan `Ctrl+Shift+F1` hingga `Ctrl+Shift+F10` | *Pilihan > Sunting fail quick run* |
| `highlight.ini` | Cara editor dan pemapar mewarnakan fail, dan pilihan editor untuknya | *Pilihan > Sunting fail serlahan* |

`Alt+F3` sentiasa menggunakan pemapar Navigator sendiri. `Alt+F4` menggunakan program `editors.ini` manakala `F4` menggunakan
editor Navigator, atau sebaliknya; lihat [editor](editor.md#membuka-fail). Setiap fail ditulis dengan contoh
pada kali pertama Navigator dimulakan. `highlight.ini` diterangkan di bawah [Penyerlahan
sintaks](editor.md#serlahan-sintaks).
