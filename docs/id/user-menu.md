# Menu pengguna dan asosiasi berkas

## Menu pengguna

`F2` membuka menu berisi perintah Anda sendiri. Navigator mencari berkas bernama `.navigator-menu.ini` di direktori
panel dan di setiap direktori di atasnya; itulah menu *lokal*. Bila tidak ada, Navigator memakai menu *global*,
yaitu `menu.ini` di direktori konfigurasi Navigator.

![Menu pengguna bawaan Navigator: empat perintah dan lima submenu](shots/user-menu.svg)

Di dalam menu, `F2` beralih antara menu lokal dan menu global, dan `F4` membuka menu yang sedang ditampilkan di
penyunting. *Opsi > Definisi menu global* dan *Definisi menu lokal* juga menyuntingnya.

### Menulis menu

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` adalah sebuah butir. Baris menjorok di bawahnya adalah perintah tambahan untuk butir yang
  sama.
- `[Name]` memulai submenu, dan `[Name/Inner]` submenu di dalamnya.
- Baris yang hanya berisi `-` adalah pemisah.
- `~` sebelum sebuah huruf menjadikannya huruf pintas butir itu. Keterangan yang diawali `F1` sampai `F12` dan
  sebuah spasi dipilih dengan tombol tersebut.

Tanda-tanda berikut mewakili berkas di bawah kursor di panel aktif:

| Yang Anda tulis | Menjadi |
|---|---|
| `!` | Nama tanpa ekstensinya |
| `.!` | Ekstensi, beserta titiknya |
| `!.!` | Nama lengkap |
| `!\` | Direktori, diakhiri `/` |
| `!/` | Direktori, tanpa `/` di akhir |
| `!!` | Sebuah `!` |

Tanda yang sama dengan `$` sebagai ganti `!` mewakili berkas di panel lain, jadi tulis `$$` untuk `$` Anda
sendiri. `%1` adalah berkas yang mendaftar nama-nama bertanda di panel aktif, dan `%2` nama-nama bertanda di panel
lain.

`%3` sampai `%9` adalah kata yang ditanyakan kepada Anda saat butir dijalankan. Baris `<Title` memberi judul pada
pertanyaan itu, dan `<=text` mengisi jawaban awal.

Nama diberi tanda kutip untuk shell bila diperlukan, jadi jangan menambahkan tanda kutip di sekelilingnya.
Perintah dijalankan di shell konsol, seolah-olah Anda mengetiknya.

## Asosiasi berkas

Lima berkas lain di direktori konfigurasi menentukan cara setiap jenis berkas ditangani. Masing-masing memiliki
satu bagian untuk setiap masker berkas.

| Berkas | Yang ditentukannya | Disunting dari |
|---|---|---|
| `extensions.ini` | Apa yang dijalankan `Enter` untuk sebuah berkas | *Opsi > Edit berkas ekstensi* |
| `viewers.ini` | Apa yang dijalankan `F3` sebagai ganti penampil | *Opsi > Penampil* |
| `editors.ini` | Apa yang dijalankan `F4` sebagai ganti penyunting | *Opsi > Editor* |
| `quickrun.ini` | Apa yang dijalankan `Ctrl+Shift+F1` sampai `Ctrl+Shift+F10` | *Opsi > Edit berkas quick run* |
| `highlight.ini` | Cara penyunting dan penampil mewarnai sebuah berkas, dan opsi penyunting untuknya | *Opsi > Edit berkas sorotan* |

`Alt+F3` selalu memakai penampil Navigator sendiri. `Alt+F4` memakai program dari `editors.ini` sementara `F4`
memakai penyunting Navigator, dan sebaliknya; lihat [penyunting](editor.md#membuka-berkas). Setiap berkas ditulis
beserta contoh saat Navigator pertama kali dijalankan. `highlight.ini` dijelaskan di [Penyorotan
sintaksis](editor.md#penyorotan-sintaks).
