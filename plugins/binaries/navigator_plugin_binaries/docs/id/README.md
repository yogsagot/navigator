# Biner

Plugin binaries menunjukkan apa sebenarnya sebuah berkas eksekusi atau pustaka. `F3` padanya membukanya sebagai pohon,
sebagaimana `F3` menampilkan data berkas JSON: buka cabang dengan `Enter` atau `Right`, cari dengan `F7`, salin nilai
dengan `Ctrl+Shift+C`. `Shift+F3` beralih ke byte berkas, dan `Alt+F3` menampilkan byte sejak awal.

Berkas dikenali dari byte pertamanya, bukan dari namanya, sehingga program tanpa ekstensi pun terbuka:

| Jenis | Asalnya |
|---|---|
| ELF | Linux, BSD, dan sebagian besar sistem Unix lain: program, pustaka `.so`, objek `.o`, modul kernel |
| PE | Windows dan EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS dan iOS, termasuk berkas universal yang memuat beberapa arsitektur |

## Isi pohon

- **Berkas**: jalur, ukuran, dan jenisnya.
- **Header**: 32 atau 64 bit, urutan byte, prosesor, tipe (program, pustaka, objek), titik masuk. Untuk ELF, juga
  interpreter program (linker dinamis).
- **Header program**, **Seksi** (ELF, PE), **Perintah muat** dan **Segmen** (Mach-O): letak tiap bagian di dalam
  berkas dan di memori.
- **Dinamis** (ELF): pustaka yang dibutuhkannya, soname-nya sendiri, dan run path-nya.
- **Pustaka yang diperlukan**: tiap pustaka yang dimuatnya, dan di mana pustaka itu akan ditemukan di komputer ini,
  atau *tidak ditemukan*. Untuk ELF, inilah yang akan dilakukan linker dinamis: run path, `LD_LIBRARY_PATH`,
  `/etc/ld.so.cache`, dan direktori bawaan, dengan hanya mengambil pustaka untuk prosesor dan ukuran yang sama.
  **Semua pustaka yang dimuat** juga menelusuri kebutuhan pustaka-pustaka itu sendiri, seperti `ldd`, tanpa menjalankan apa
  pun. Untuk berkas Windows, hanya direktorinya sendiri yang diperiksa.
- **Simbol**, **Simbol dinamis** (ELF, Mach-O), **Impor** dan **Ekspor** (PE): tiap nama, jenisnya, dan alamatnya,
  atau *tidak terdefinisi* bila pustaka lain yang menyediakannya.
- **String**: deretan teks yang dapat dibaca di dalam berkas, sebagaimana `strings` menemukannya, masing-masing di
  bawah offset-nya.
- **Masalah**: apa yang tidak dapat dibaca, bila berkas rusak atau terpotong. Apa yang dapat dibaca tetap ditampilkan.

Berkas besar dibaca di bawah kotak *Membaca berkas*, yang dapat dibatalkan dengan `Esc`. Hanya berkas di disk yang
dibaca dengan cara ini; di drive lain `F3` menampilkan byte.

Menu klik kanan panel (di bawah *Plugin*) memuat *Informasi biner* pada berkas eksekusi atau pustaka, yang membuka
pohon bahkan saat `F3` diatur untuk menampilkan byte.

## Pengaturan

`Opsi > Pengaturan > Biner`:

| Pengaturan | Fungsinya |
|---|---|
| *F3 membuka informasi berkas eksekusi* | Bila mati, `F3` menampilkan byte berkas biner seperti berkas lainnya; menu klik kanan (di bawah *Plugin*) tetap membuka pohon |
| *String terpendek* | Jumlah karakter berturut-turut paling sedikit yang dihitung sebagai string (awalnya 6) |
| *Maks. string ditampilkan* | Jumlah string terbanyak yang dimuat pohon (awalnya 50000); 0 tidak mencantumkan satu pun dan membaca lebih cepat |
