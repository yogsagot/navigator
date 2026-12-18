# Kontrol versi

Plugin kontrol versi menandai berkas di panel untuk salinan kerja Mercurial, Subversion, dan Jujutsu, seperti plugin git
menandainya untuk git. Di direktori sebuah salinan kerja, setiap entri yang berubah mendapat sebuah huruf setelah
namanya, dalam warna entri *VCS* di `Opsi > Warna`:

| Huruf | Arti |
|---|---|
| `M` | Diubah |
| `A` | Ditambahkan |
| `D` | Dihapus, atau hilang dari disk |
| `R` | Diganti nama, atau diganti |
| `U` | Dalam konflik |
| `?` | Tidak dilacak (Mercurial dan Subversion; Jujutsu melacak setiap berkas) |
| `!` | Diabaikan, bila hal itu diminta di pengaturan |

Direktori mengambil huruf terkuat dari apa yang berubah di bawahnya, sehingga Anda dapat mengikuti sebuah perubahan dari
atas ke bawah.

Huruf-huruf itu dibaca dengan menjalankan `hg status`, `svn status`, atau `jj diff --summary` di latar belakang saat
panel membaca direktorinya: panel tidak menunggunya, dan huruf-huruf itu muncul sesaat kemudian. Huruf-huruf itu dibaca
lagi setiap kali panel dibaca ulang (`Ctrl+R`, setelah penyalinan, saat sebuah berkas disimpan). Tidak ada yang ditulis
ke salinan kerja, dan tidak ada yang diminta dari server: status Subversion hanya milik salinan kerja itu sendiri.
Jujutsu mencatat perubahan salinan kerja terlebih dahulu, seperti yang dilakukan setiap perintah `jj`.

Perintah untuk setiap jenis harus terpasang (`hg`, `svn`, `jj`); tanpanya, salinan kerja jenis itu tidak menampilkan
huruf sama sekali.

## Jujutsu dan git bersama

Repositori Jujutsu yang dibuat dengan `jj git init --colocate` juga merupakan repositori git, dan huruf-huruf plugin git
muncul di sana. Plugin ini menyerahkan repositori seperti itu kepada git, kecuali *colocated_jj* diaktifkan; maka huruf
Jujutsu juga ditampilkan, di sebelah kiri huruf git.

## Pengaturan

Di `navigator.ini`, di bawah `[plugin_vcs]`:

| Pengaturan | Fungsinya |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Setiap jenis hidup atau mati (semuanya hidup pada awalnya) |
| `colocated_jj` | Huruf Jujutsu di repositori yang juga milik git (mati pada awalnya) |
| `show_ignored` | Menandai berkas yang diabaikan dengan `!` (mati pada awalnya: lebih lambat di salinan kerja yang besar) |
