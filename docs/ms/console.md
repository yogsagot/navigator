# Baris arahan dan konsol

Di bawah panel terdapat baris arahan, dan di belakang tetingkap terdapat konsol: terminal tempat shell anda berjalan.

## Baris arahan

Apa sahaja yang anda taip semasa panel memegang papan kekunci akan masuk ke baris arahan. `Enter` menjalankannya dalam
shell, dalam direktori panel aktif, dan outputnya muncul dalam konsol.

![Baris arahan dengan 'cat s' ditaip dan senarai dua nama yang melengkapkannya](shots/completion.svg)

| Kekunci | Fungsi |
|---|---|
| `Enter` | Jalankan arahan |
| `Ctrl+Enter` | Letakkan nama fail di bawah kursor pada baris |
| `Ctrl+E`, `Ctrl+X` | Panggil semula arahan sebelumnya dan seterusnya |
| `Tab` | Lengkapkan perkataan yang sedang ditaip, apabila baris ada teks |
| `Esc` | Kosongkan baris |

Selagi baris ada teks, `Left`, `Right`, `Home` dan `End` menyuntingnya. `Enter` pada program dalam panel menjalankannya.

Selepas arahan, panel membaca semula direktorinya, dan panel aktif mengikut shell jika arahan itu
menukar direktori.

## Konsol

`Ctrl+O` menyembunyikan tetingkap dan memaparkan konsol; `Ctrl+O` sekali lagi mengembalikannya. Selagi tetingkap
disembunyikan, kekunci masuk ke shell, atau ke program yang berjalan di dalamnya.

![Konsol: dua arahan ditaip pada prompt shell, ls -l dan git status --short, dengan outputnya, dan baris arahan di bahagian bawah](shots/console.svg)

`Shift+PgUp` dan `Shift+PgDn` menatal ke belakang melalui apa yang telah dipaparkan konsol, dan `Shift+Up` dan `Shift+Down`
menatal satu baris.

Selagi program berjalan dalam konsol, ia mendapat setiap kekunci, termasuk `F1` dan `F10`; keluar daripada program
dengan caranya sendiri dahulu.

## Arahan dalam tetingkap

Arahan boleh berjalan dalam tetingkapnya sendiri, di sebelah panel, dan bukan pada konsol. Mulakan baris arahan
dengan `&`, atau tekan `Shift+Enter` sebagai ganti `Enter`.

![Shell jauh dalam tetingkap bertajuk ssh backup@files.example.org: ucapan pelayan dan arahan df dengan outputnya](shots/command-window.svg)

Program dalam tetingkap itu mendapat setiap kekunci kecuali yang membawa tetingkap lain ke hadapan. Apabila ia tamat, tetingkap
mengekalkan outputnya dan tajuknya menyatakan bagaimana ia tamat; `Esc` atau `Enter` menutupnya. Menutup tetingkap semasa
program berjalan akan menamatkan program itu.

*Utiliti > Shell jauh* membuka shell pada pelayan, dalam bekas atau pada peranti dalam tetingkap sedemikian.

## Jalankan arahan

*Fail > Jalankan arahan OS* meminta arahan pada baris yang berkongsi sejarah baris arahan.

- *Di tetingkap* menjalankannya dalam tetingkapnya sendiri, bukan pada konsol.
- *Dizum* membuka tetingkap itu di atas seluruh desktop.
- *Modal* mengekalkan papan kekunci dalam tetingkap itu sehingga ia ditutup.

## Sejarah arahan

`Alt+F8`, atau *Utiliti > Sejarah Arahan*, menyenaraikan arahan yang telah anda taip, yang terbaharu di bawah.

![Kotak Sejarah arahan: enam arahan, yang pertama ditandakan sebagai dikekalkan, dan butang Jalankan, Buang, Sunting, Matikan dan Batal](shots/command-history.svg)

- *Jalankan*, atau `Enter`, menjalankan arahan di bawah kursor.
- *Buang* meletakkannya pada baris arahan tanpa menjalankannya.
- *Sunting* mengubahnya dalam kotak; arahan yang diubah menjadi yang terbaharu.
- *Matikan*, atau `Del`, mengeluarkannya daripada sejarah.

Menaip pada senarai masuk ke baris *Penapis* di atasnya, dan senarai hanya memaparkan arahan yang mengandungi teks itu, tanpa mengira huruf besar atau kecil; `Esc` mengosongkannya, begitu juga *X* di sebelahnya.

*Utiliti > Cari sejarah fuzzy*, `Alt+Shift+F8`, mencari arahan yang ditaip di sini dan dalam shell dengan `fzf`.

## Sejarah fail

`Alt+PgDn` menyenaraikan fail yang pernah dipapar dan `Alt+PgUp` fail yang pernah disunting; ia ialah *Sejarah Lihat Fail* dan
*Sejarah Sunting Fail* dalam menu *Utiliti*. *Buka* membuka semula fail di bawah kursor, dan *Padam catatan*
mengeluarkannya daripada senarai.
