# Git

Pemalam git membawa git ke Navigator: status setiap fail dan branch dalam panel, serta alat git PyCharm -- sejarah
repositori dengan branch-nya, tetingkap untuk stage dan commit perubahan, dan kotak branch. Ia bekerja pada repositori
tempat panel aktif berada dan menjalankan arahan `git` sendiri, jadi ia hanya memerlukan git dipasang.

| Arahan | Kekunci | Apa yang dibukanya |
|---|---|---|
| `Utiliti > Pemalam > Git > Log` | `Ctrl+Shift+G` | [Log](#log) |
| `Utiliti > Pemalam > Git > Commit...` | `Alt+Shift+G` | [Tetingkap Commit](#tetingkap-commit) |
| `Utiliti > Pemalam > Git > Branch...` | `Ctrl+Shift+B` | [Branch](#branch) |

Kekunci yang sudah digunakan oleh pemalam lain atau kekunci pintas anda sendiri dibiarkan bebas; `Pilihan >
Konfigurasi > Kekunci pintas` menyenaraikan kekunci tetingkap di bawah *Log git* dan *Commit git*. Di luar repositori, arahan itu
dikelabukan dan menu menyatakan sebabnya. Menu klik kanan fail dalam panel (di bawah *Pemalam*) mempunyai *Git: sejarah
fail ini*, yang membuka Log bagi fail itu sahaja.

## Log

Branch berada di sebelah kiri: *Semua branch*, yang di-checkout (*HEAD*), branch tempatan, branch jauh mengikut remote,
dan tag. `Enter` pada satu branch menunjukkan sejarahnya.

Commit berada di sebelah kanan, yang terbaru dahulu, setiap satu dengan graf commit, branch dan tag padanya, subjek,
pengarang, tarikh dan hash pendeknya. Taipan masuk ke baris *Penapis* di atasnya, yang mengekalkan commit yang subjek,
pengarang atau hash-nya mengandungi setiap perkataan yang ditaip. Log membaca seberapa banyak commit seperti yang
dinyatakan oleh `Pilihan > Tetapan > Git` (1000 pada mulanya).

Di bawah commit terdapat commit di bawah kursor (hash, pengarang, tarikh dan seluruh mesejnya) dan fail yang
diubahnya. `Enter` atau `F3` pada fail menunjukkannya bersebelahan dengan versinya sebelum commit.

| Kekunci | Apa yang dilakukannya |
|---|---|
| `Tab`, `Shift+Tab` | Beralih antara branch, commit dan fail |
| `Enter` | Pada branch, tunjukkan sejarahnya; pada commit, pergi ke failnya; pada fail, tunjukkan perubahannya |
| `F3` | Fail di bawah kursor bersebelahan dengan versinya sebelum commit |
| `Ctrl+A` | Sejarah setiap branch |
| `Ctrl+R` | Baca repositori semula |
| `Esc` | Tutup tetingkap |

## Tetingkap Commit

Perubahan dalam work tree, di bawah *Konflik*, *Di-stage*, *Perubahan* dan *Tidak dijejak*, setiap fail dengan huruf
yang diberikan oleh panel: `M` diubah suai, `A` ditambah, `D` dipadam, `R` dinamakan semula, `?` tidak dijejak, `U`
dalam konflik. Fail yang berubah dalam apa yang di-stage dan juga selepasnya disenaraikan dua kali.

| Kekunci | Apa yang dilakukannya |
|---|---|
| `Space`, `Ins` | Stage fail di bawah kursor, atau unstage jika ia sudah di-stage; pada tajuk kumpulan, seluruh kumpulan. Stage fail yang dalam konflik menandakannya sebagai selesai |
| `Gray +`, `Gray -` | Stage setiap perubahan, unstage semuanya |
| `Enter`, `F3` | Fail bersebelahan dengan versinya yang lain: fail yang di-stage bersebelahan dengan versi HEAD, yang lain bersebelahan dengan apa yang di-stage |
| `F4` | Sunting fail |
| `Ctrl+Enter` | Commit |
| `Ctrl+R` | Baca work tree semula |

Tulis mesej dalam baris *Mesej*, atau keseluruhannya dalam editor Navigator dengan *Mesej...*: simpan di sana, dan
tetingkap mengambilnya kembali. Tandakan *Pinda* untuk mengubah commit terakhir dan bukannya membuat yang baharu; mesej
kosong kemudian diisi dengan mesej commit terakhir. *Commit* dikelabukan sehingga ada sesuatu yang di-stage dan ada
mesej. *Kembalikan...* membatalkan perubahan pada fail di bawah kursor (atau pada seluruh kumpulan, pada tajuknya)
selepas bertanya; fail yang tidak dijejak oleh git dibiarkan.

Tetingkap membaca work tree semula setiap kali Navigator menyimpan fail atau selesai menyalin, memindah atau memadam.

Pemalam lain boleh menambah cara menulis mesej pada menu *Git* tetingkap: *Cadangkan mesej (Pembantu)...* daripada
pemalam assistant menulis satu daripada apa yang di-stage.

## Branch

Kotak branch: yang di-checkout ialah tajuknya, kemudian *Branch baharu...*, *Checkout tag atau semakan...*, branch
tempatan dan branch jauh. Memilih branch membuka apa yang boleh dilakukan padanya:

- *Checkout* bertukar kepadanya. Branch jauh di-checkout sebagai branch tempatan baharu yang menjejakinya.
- *Branch baharu daripada...* membuat branch yang bermula di situ dan men-checkout-nya.
- *Merge ke yang semasa* menggabungkannya ke dalam branch yang di-checkout. Apabila merge berhenti kerana konflik,
  sebuah kotak menyatakannya: selesaikan konflik itu, stage fail dalam tetingkap Commit dan commit.
- *Namakan semula...* menamakan semula branch tempatan.
- *Padam* memadam branch tempatan selepas bertanya. Branch yang commit-nya tiada dalam branch lain hanya dipadam
  selepas soalan kedua.

Apabila git menolak (contohnya perubahan dalam work tree yang akan ditimpa oleh checkout), mesejnya sendiri
ditunjukkan. Selepas setiap perubahan, panel dan tetingkap pemalam yang terbuka membaca repositori semula.

## Status dalam panel

Dalam work tree git, setiap fail dan direktori yang disenaraikan oleh panel berakhir dengan huruf, dalam warna entri
*VCS* dalam `Pilihan > Warna`:

| Huruf | Maksud |
|---|---|
| `M` | Diubah suai |
| `A` | Ditambah (di-stage) |
| `D` | Dipadam |
| `R` | Dinamakan semula atau disalin |
| `?` | Tidak dijejak |
| `!` | Diabaikan |
| `U` | Tidak di-merge: konflik yang perlu diselesaikan |

Direktori mengambil huruf paling kuat daripada apa yang berubah di bawahnya (`U`, kemudian `M`, `D`, `R`, `A`, `?`);
fail yang diabaikan tidak menyatakan apa-apa tentang direktorinya. Tajuk panel menamakan branch, dengan berapa jauh ia
di hadapan dan di belakang upstream-nya (`main ↑2↓1`; HEAD yang terlerai menunjukkan commit-nya), dan petua alat tajuk
menyatakan perkara yang sama dalam perkataan. Branch memberi laluan sebelum laluan fail dipotong terlalu pendek untuk
dibaca.

Git dibaca selepas setiap penyenaraian, pada bebenang pemalam sendiri, jadi `git status` yang perlahan tidak pernah
menahan panel. Dengan *Kemas kini panel automatik* dihidupkan (`Pilihan > Pengurus Fail > Tetapan`), `git add` atau
`git commit` yang dibuat di luar Navigator kelihatan serta-merta. Hanya cakera tempatan dibaca, tidak pernah arkib atau
senarai *Cari:*.

## Tetapan

`Pilihan > Tetapan > Git`:

| Tetapan | Apa yang dilakukannya |
|---|---|
| *Commit dibaca sekali gus* | Berapa banyak commit yang dibaca oleh Log |
| *Lukis graf commit* | Graf di sebelah subjek |
| *Buka Log pada semua branch* | Log bermula pada sejarah setiap branch, jika tidak pada branch yang di-checkout |
| *Status git* | Huruf setiap fail dan branch dalam panel ([Status dalam panel](#status-dalam-panel)) |
