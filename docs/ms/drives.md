# Tempat selain cakera

Panel boleh menunjukkan lebih daripada direktori cakera anda. Di mana-mana pun ia berada, fail dipaparkan, disunting, disalin dan
dipadam dengan cara yang sama.

## Arkib

`Enter` pada arkib, seperti fail zip atau tar, masuk ke dalamnya seolah-olah ia direktori. Salin fail keluar
daripadanya, atau ke dalamnya, dengan `F5`. [Arkib](archives.md) merangkumi pembuatan dan pengekstrakan.

## Pelayan, bekas dan peranti

*Utiliti > Pautan* membuka panel pada mesin atau perkhidmatan lain. Setiap entri menyimpan senarai sambungan yang telah anda
buat, untuk bersambung semula; [Sambungan](connections.md) menerangkan kotaknya.

| Entri | Apa yang dicapainya |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Pelayan melalui SSH |
| *FTP* | Pelayan FTP atau FTPS |
| *SMB* | Kongsi Windows |
| *S3* | Baldi dalam S3 atau perkhidmatan yang serasi |
| *Bekas Docker*, *Bekas Podman* | Fail di dalam bekas yang sedang berjalan |
| *Peranti Android* | Telefon atau tablet, melalui `adb` |
| *Remote rclone* | Mana-mana remote yang disediakan dalam `rclone`, seperti Google Drive atau Dropbox |
| *Pautan GVfs/KIO* | Apa sahaja yang dapat dicapai oleh desktop, seperti telefon melalui MTP atau pelayan WebDAV |

Entri berwarna kelabu apabila program yang diperlukannya tidak dipasang; tip alatnya menamakan program itu.

Anda juga boleh menaip alamat di tempat direktori diminta, seperti `sftp://user@host/dir` atau
`smb://host/share`.

*Utiliti > Shell jauh* membuka shell pada pelayan, dalam bekas atau pada peranti. *Utiliti >
Putuskan*, `Alt+H`, menutup sambungan; panel yang menunjukkannya kembali ke cakera.

## Volum

*Cakera > Volum* menyenaraikan cakera dan media boleh alih, serta melekap, menyahlekap dan melentingkannya.

![Tetingkap Volum: tiga volum dengan jenisnya, tahap penuhnya, serta ruang kosong dan saiznya](shots/volumes.svg)

### Imej cakera

`Enter` pada imej cakera, fail `.iso` atau `.img`, atau *Cakera > Lekap imej* dengan kursor padanya, melekapkannya
secara baca sahaja dan membukanya dalam panel. *Cakera > Nyahlekap imej*, di dalam imej atau padanya, menyahlekapnya semula dan membawa
panel yang berada di dalamnya kembali ke fail imej. Ini memerlukan udisks2, yang dijalankan oleh kebanyakan desktop; *ENTER
melekapkan imej cakera* pada halaman [Panel fail](settings.md#panel-fail) dalam tetapan mematikan bahagian `Enter`.

## Tong Sampah

![Tong Sampah dalam panel: satu direktori dan empat fail yang dipadam, serta dari mana fail di bawah kursor datang dan bila ia dipadam](shots/trash.svg)

`F8` mengalihkan fail pada cakera ke Tong Sampah dan bukan memadamnya apabila *F8 mengalihkan ke Tong Sampah* ditandakan pada halaman
[Panel fail](settings.md#panel-fail) dalam tetapan. Kotak [Padam](file-operations.md#padam) kemudian
mempunyai *Alihkan ke Tong Sampah* yang ditandakan; nyahtandakannya untuk memadam fail itu selama-lamanya. [Buat asal](file-operations.md#buat-asal), `Ctrl+Z`, mengembalikan
alihan terakhir ke Tong Sampah.

*Cakera > Sampah*, atau klik dua kali pada tong sampah, menunjukkan fail dalam Tong Sampah di panel aktif. Baris
di bawah panel menyatakan dari mana fail di bawah kursor datang dan bila ia dipadam.

- *Fail > Pulihkan dari Tong Sampah* mengembalikan fail yang dipilih ke tempat asalnya.
- `F8` di situ memadamnya selama-lamanya.
- `F5` menyalinnya keluar, seperti dari mana-mana direktori.

*Cakera > Kosongkan Tong Sampah* memadam semua yang ada dalam Tong Sampah selama-lamanya, selepas bertanya.

## Tanda buku

`Alt+F1` dan `Alt+F2` membuka senarai direktori bertanda buku untuk panel kiri dan kanan, dan `Alt+C` untuk
panel aktif. [Tanda buku](bookmarks.md) menerangkan kekunci senarai itu.
