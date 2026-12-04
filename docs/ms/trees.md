# Pepohon direktori

Pepohon memaparkan direktori dengan direktori di dalamnya diinden di bawahnya.

| Kekunci | Fungsinya |
|---|---|
| `Up`, `Down` | Gerakkan kursor |
| `Right` | Buka direktori dan masuk ke dalamnya |
| `Left` | Pergi ke direktori yang menempatkannya |
| `+`, `-` atau `Space` | Buka atau tutup direktori |
| `*` | Buka setiap direktori |
| `Enter` | Pilih direktori |
| `Ctrl+S` | Cari: taip permulaan nama; `/` diteruskan di dalam direktori yang ditemui |

Pepohon memaparkan direktori tersembunyi apabila panel memaparkannya (`Ctrl+H`).

## Pepohon di sebelah panel

`Ctrl+T` meletakkan pepohon di tempat panel yang tidak aktif. Ia mengikut panel aktif, dan panel
mengikutnya: meletakkan kursor pada direktori dalam pepohon memaparkan direktori itu dalam panel. Jika *Tukar direktori automatik*
tidak ditandakan pada halaman [Panel fail](settings.md#panel-fail) dalam tetapan, hanya `Enter` yang berbuat demikian.

![Pepohon direktori di tempat panel, dengan laluan direktori dan bilangan failnya di bawahnya](shots/tree-panel.svg)

## Tukar direktori

`Alt+T` membuka pepohon dalam kotak untuk memilih direktori panel aktif. *CiptaDir* membuat direktori di bawah
kursor, dan *Baca semula* membaca pepohon sekali lagi.

![Kotak Pilih Direktori: pepohon di sebelah kiri dengan kursor pada src, dan butangnya di sebelah kanan](shots/change-directory.svg)

## Tetingkap pepohon

![Tetingkap Pepohon Direktori: direktori projek, src terbuka dan di bawah kursor, serta bilangan fail di dalamnya dan saiznya di bawah](shots/tree-window.svg)

*Cakera > Pepohon direktori* membuka pepohon dalam tetingkapnya sendiri pada desktop, yang kekal terbuka semasa anda bekerja
di tempat lain. `Enter` pada direktori menghantar panel aktif pengurus fail aktif ke sana. Tetingkap ini mempunyai menu
*Pepohon* tersendiri, dengan *Baca semula* (`Ctrl+R`), *Carian pantas* (`Ctrl+S`) dan *Tutup*; `Esc` juga menutupnya.

## Saiz direktori

*Cakera > Saiz direktori* mengukur direktori panel aktif dan menyenaraikan isinya mengikut saiz, supaya anda dapat melihat
apa yang memakan ruang.

![Tetingkap Saiz direktori: saiz setiap entri, bahagiannya sebagai bar, dan bilangan entri di dalamnya, yang terbesar dahulu](shots/directory-sizes.svg)

| Kekunci | Fungsinya |
|---|---|
| `Enter`, `Right` | Masuk ke direktori |
| `Backspace`, `Left` | Keluar semula |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Isih mengikut nama, saiz, bilangan entri; menekan lagi membalikkan susunan |
| `Ctrl+A` | Bertukar antara saiz kandungan dan ruang yang diambil pada cakera |
| `F8`, `Del` | Padam, seperti dalam panel |
| `Ctrl+R` | Ukur semula |
