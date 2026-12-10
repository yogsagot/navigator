# Pohon direktori

Pohon menampilkan direktori dengan direktori di dalamnya diberi indentasi di bawahnya.

| Tombol | Fungsinya |
|---|---|
| `Up`, `Down` | Memindahkan kursor |
| `Right` | Membuka direktori dan masuk ke dalamnya |
| `Left` | Pergi ke direktori tempat direktori itu berada |
| `+`, `-` atau `Space` | Membuka atau menutup direktori |
| `*` | Membuka setiap direktori |
| `Enter` | Memilih direktori |
| `Ctrl+S` | Mencari: ketikkan awal sebuah nama; `/` melanjutkan di dalam direktori yang ditemukan |

Pohon menampilkan direktori tersembunyi jika panel menampilkannya (`Ctrl+H`).

## Pohon di samping panel

`Ctrl+T` menaruh pohon di tempat panel yang tidak aktif. Pohon mengikuti panel aktif, dan panel mengikuti pohon:
mendiamkan kursor pada sebuah direktori di pohon menampilkan direktori itu di panel. Jika *Ganti direktori
otomatis* tidak dicentang di halaman [Panel berkas](settings.md#panel-berkas) di pengaturan, hanya `Enter` yang
melakukannya.

![Pohon direktori di tempat sebuah panel, dengan jalur direktori dan jumlah berkasnya di bawahnya](shots/tree-panel.svg)

## Ganti direktori

`Alt+T` membuka pohon di dalam kotak untuk memilih direktori panel aktif. *BuatDir* membuat direktori di bawah
kursor, dan *Baca ulang* membaca ulang pohonnya.

![Kotak Pilih Direktori: pohon di kiri dengan kursor pada src, dan tombol-tombolnya di kanan](shots/change-directory.svg)

## Jendela pohon

![Jendela Pohon Direktori: direktori proyek, src terbuka dan berada di bawah kursor, serta jumlah berkas di dalamnya dan ukurannya di bagian bawah](shots/tree-window.svg)

*Disk > Pohon direktori* membuka pohon di jendelanya sendiri di desktop, yang tetap terbuka selama Anda bekerja di
tempat lain. `Enter` pada sebuah direktori mengirim panel aktif dari pengelola berkas aktif ke sana. Jendela ini
memiliki menu *Pohon* sendiri, dengan *Baca ulang* (`Ctrl+R`), *Pencarian cepat* (`Ctrl+S`) dan *Tutup*; `Esc`
juga menutupnya.
