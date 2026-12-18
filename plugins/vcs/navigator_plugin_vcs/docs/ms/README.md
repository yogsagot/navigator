# Kawalan versi

Pemalam kawalan versi menandakan fail dalam panel untuk salinan kerja Mercurial, Subversion dan Jujutsu, sama seperti
pemalam git menandakannya untuk git. Dalam direktori salinan kerja, setiap entri yang berubah mendapat huruf selepas
namanya, dalam warna entri *VCS* dalam `Pilihan > Warna`:

| Huruf | Maksud |
|---|---|
| `M` | Diubah suai |
| `A` | Ditambah |
| `D` | Dipadam, atau tiada pada cakera |
| `R` | Dinamakan semula, atau diganti |
| `U` | Dalam konflik |
| `?` | Tidak dijejak (Mercurial dan Subversion; Jujutsu menjejak setiap fail) |
| `!` | Diabaikan, apabila itu diminta dalam tetapan |

Direktori mengambil huruf paling kuat daripada apa yang berubah di bawahnya, jadi anda boleh mengikuti perubahan ke
bawah dari atas.

Huruf dibaca dengan menjalankan `hg status`, `svn status` atau `jj diff --summary` di latar belakang apabila panel
membaca direktorinya: panel tidak menunggunya, dan huruf muncul sejurus kemudian. Huruf dibaca semula setiap kali panel
dibaca semula (`Ctrl+R`, selepas salinan, apabila fail disimpan). Tiada apa-apa ditulis ke salinan kerja, dan tiada
apa-apa diminta daripada pelayan: status Subversion adalah milik salinan kerja itu sahaja. Jujutsu merekodkan
perubahan salinan kerja terlebih dahulu, seperti yang dilakukan oleh setiap arahan `jj`.

Arahan untuk setiap jenis mesti dipasang (`hg`, `svn`, `jj`); tanpanya, salinan kerja jenis itu hanya tidak
menunjukkan sebarang huruf.

## Jujutsu dan git bersama

Repositori Jujutsu yang dibuat dengan `jj git init --colocate` juga merupakan repositori git, dan huruf pemalam git
ditunjukkan di sana. Pemalam menyerahkan repositori sedemikian kepada git melainkan *colocated_jj* ditetapkan, dan
ketika itu huruf Jujutsu turut ditunjukkan, di sebelah kiri huruf git.

## Tetapan

Dalam `navigator.ini`, di bawah `[plugin_vcs]`:

| Tetapan | Apa yang dilakukannya |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Setiap jenis hidup atau mati (semuanya hidup pada mulanya) |
| `colocated_jj` | Huruf Jujutsu dalam repositori yang juga repositori git (dimatikan pada mulanya) |
| `show_ignored` | Tandakan fail yang diabaikan dengan `!` (dimatikan pada mulanya: lebih perlahan dalam salinan kerja yang besar) |
