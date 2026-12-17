# Binari

Pemalam binaries menunjukkan apakah sesuatu fail boleh laku atau pustaka. `F3` padanya membukanya sebagai pepohon,
sama seperti `F3` memaparkan data fail JSON: buka cabang dengan `Enter` atau `Right`, cari dengan `F7`, salin nilai
dengan `Ctrl+Shift+C`. `Shift+F3` beralih kepada bait fail, dan `Alt+F3` memaparkan bait sejak awal.

Fail dikenali melalui bait pertamanya, bukan namanya, jadi program tanpa sambungan juga dibuka:

| Jenis | Dari mana asalnya |
|---|---|
| ELF | Linux, sistem BSD dan kebanyakan sistem Unix lain: program, pustaka `.so`, objek `.o`, modul kernel |
| PE | Windows dan EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS dan iOS, termasuk fail universal yang memuatkan beberapa seni bina |

## Kandungan pepohon

- **Fail**: laluan, saiz dan jenisnya.
- **Pengepala**: 32 atau 64 bit, susunan bait, pemproses, jenis (program, pustaka, objek), titik masuk. Bagi ELF,
  juga pentafsir program (pemaut dinamik).
- **Pengepala program**, **Seksyen** (ELF, PE), **Arahan muat** dan **Segmen** (Mach-O): di mana setiap bahagian
  berada dalam fail dan dalam memori.
- **Dinamik** (ELF): pustaka yang diperlukannya, soname miliknya sendiri dan laluan jalannya (run paths).
- **Pustaka yang diperlukan**: setiap pustaka yang dimuatkannya, dan di mana ia akan ditemui pada komputer ini, atau
  *tidak ditemui*. Bagi ELF, inilah yang akan dilakukan oleh pemaut dinamik: laluan jalan, `LD_LIBRARY_PATH`,
  `/etc/ld.so.cache` dan direktori lalai, dengan hanya mengambil pustaka untuk pemproses dan saiz yang sama. **Semua
  pustaka dimuatkan** turut mengikut keperluan pustaka itu sendiri, seperti yang dilakukan oleh `ldd`, tanpa
  menjalankan apa-apa. Bagi fail Windows, hanya direktorinya sendiri dicari.
- **Simbol**, **Simbol dinamik** (ELF, Mach-O), **Import** dan **Eksport** (PE): setiap nama, jenisnya dan alamatnya,
  atau *tidak ditakrif* apabila pustaka lain menyediakannya.
- **Rentetan**: jujukan teks boleh baca dalam fail, seperti yang ditemui oleh `strings`, setiap satu di bawah ofsetnya.
- **Masalah**: apa yang tidak dapat dibaca, apabila fail rosak atau terpotong. Apa yang dapat dibaca tetap
  dipaparkan.

Fail yang besar dibaca di bawah kotak *Membaca fail*, yang boleh dibatalkan dengan `Esc`. Hanya fail pada cakera
dibaca dengan cara ini; pada pemacu lain `F3` memaparkan bait.

Menu klik kanan panel (di bawah *Pemalam*) mempunyai *Maklumat binari* pada fail boleh laku atau pustaka, yang
membuka pepohon walaupun `F3` ditetapkan untuk memaparkan bait.

## Tetapan

`Pilihan > Tetapan > Binari`:

| Tetapan | Apa yang dilakukannya |
|---|---|
| *F3 membuka maklumat fail boleh laku* | Jika dimatikan, `F3` memaparkan bait fail binari seperti bagi mana-mana fail; menu klik kanan (di bawah *Pemalam*) masih membuka pepohon |
| *Rentetan terpendek* | Bilangan aksara berturut-turut paling sedikit yang dikira sebagai rentetan (6 pada mulanya) |
| *Maks. rentetan disenaraikan* | Bilangan rentetan paling banyak yang dimuatkan dalam pepohon (50000 pada mulanya); 0 tidak menyenaraikan apa-apa dan membaca lebih pantas |
