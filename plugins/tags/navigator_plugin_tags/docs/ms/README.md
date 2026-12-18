# Tag

Pemalam tags membolehkan anda meletakkan tag pada fail dan direktori dengan perkataan anda sendiri ("kerja",
"invois", "untuk dibaca") dan menemuinya semula mengikut tag. Tag itu ialah tag yang digunakan oleh Dolphin KDE: ia
disimpan bersama setiap fail dalam atribut lanjutan `user.xdg.tags` fail itu, jadi tag yang diberi dalam Navigator
kelihatan dalam Dolphin dan sebaliknya, dan ia ikut bersama fail apabila fail itu disalin atau dialihkan pada jenis
cakera yang sama.

## Melihat tag

- Nama yang bertag mempunyai `•` selepasnya dalam panel.
- Kotak *Tetapan Lajur* (`Alt+K`) mempunyai lajur *Tag* untuk paparan terperinci, dimatikan pada mulanya, yang
  menyenaraikan tag setiap fail.
- `Alt+B` (susunan) mempunyai *mengikut tag*: fail bertag dahulu, dikumpulkan mengikut tagnya, dan fail tanpa tag
  paling akhir.

## Tag fail

Pilih fail (atau letakkan kursor pada satu fail) dan pilih `Utiliti > Pemalam > Tag > Tag...`, atau *Tag...* dalam
menu klik kanan panel (di bawah *Pemalam*). Kotak itu memaparkan tag yang dikongsi oleh semua fail tersebut,
dipisahkan dengan koma. Ubah tag itu dan tekan `Enter`:

- tag yang anda tambah ditambah pada setiap fail yang dipilih;
- tag yang anda buang dibuang daripada setiap fail yang dipilih;
- tag lain setiap fail dibiarkan seperti sedia ada.

Mengosongkan baris itu membuang tag yang dikongsi. Tag tidak boleh mengandungi koma.

Tag ditulis seperti atribut fail ditulis (`Alt+E`), jadi pemalam yang melindungi fail anda boleh menolaknya, dan
*Sebagai root* ditawarkan apabila anda tiada kebenaran. `Fail > Buat asal` (`Ctrl+Z`) mengembalikan tag seperti
sebelumnya.

## Cari mengikut tag

`Utiliti > Pemalam > Tag > Cari mengikut tag...` meminta satu tag dan menyenaraikan setiap fail dan direktori di
bawah direktori panel yang mempunyainya, tanpa mengira huruf besar atau kecil (`Red` menemui `red`). Senarai itu
ialah senarai hasil carian: gunakan fail di situ seperti dalam mana-mana panel, dan `..` membawa anda kembali.

## Di mana tag berfungsi

Hanya pada fail pada cakera komputer ini, dan hanya di tempat sistem fail menyimpan atribut lanjutan. Sistem fail
biasa Linux menyimpannya (ext4, Btrfs, XFS, dan tmpfs pada kernel terkini); pemacu FAT dan exFAT tidak, dan sesetengah
perkongsian rangkaian juga tidak. Fail di situ hanya tidak mempunyai tag. Arkib dan panel jauh juga tidak
mempunyainya.
