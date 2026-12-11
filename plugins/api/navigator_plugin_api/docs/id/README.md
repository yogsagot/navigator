# Klien API

![Sebuah permintaan di klien API: metode dan URL, lingkungan, halaman-halaman permintaan, dan JSON yang diterima](shots/api-request.svg)

Klien API mengirim permintaan HTTP dan menampilkan apa yang kembali, seperti Postman dan Bruno. Ia menyimpan permintaan
seperti Bruno: sebuah **koleksi** adalah folder yang berisi berkas `bruno.json`, dan setiap permintaan adalah berkas
teks `.bru` di dalamnya, sehingga koleksi dapat dijelajahi di panel, disimpan di git, dan dibuka juga di Bruno.

`Enter` pada berkas `.bru` membuka permintaan itu di jendelanya. *Utilitas > Plugin > Klien API* berisi sisanya:

| Entri | Fungsinya |
|---|---|
| *Permintaan baru...* | Permintaan di direktori panel, namanya diisi di sebuah kotak. Direktori yang tidak termasuk koleksi mana pun dijadikan koleksi |
| *Impor cURL...* | Perintah `curl` yang ditempel, dibuka sebagai permintaan baru |
| *Impor Postman...* | Koleksi Postman (v2.1) dijadikan koleksi di folder baru dalam direktori panel |
| *Impor OpenAPI...* | Dokumen OpenAPI 3 (JSON atau YAML) dijadikan koleksi: satu permintaan untuk setiap operasi, satu folder untuk setiap tag, satu lingkungan untuk setiap server |
| *Lingkungan...* | Lingkungan koleksi tempat panel berada |
| *Riwayat...* | Apa yang telah dikirim, terbaru lebih dulu |

## Jendela permintaan

Baris teratas berisi metode, URL, dan *Kirim*; baris di bawahnya, **lingkungan** yang mengisi `{{variables}}`
permintaan. Di bawahnya ada halaman-halaman permintaan:

- *Parameter*: kueri. Ia mengikuti URL, dan URL mengikutinya.
- *Header*: header permintaan itu sendiri. Header folder-foldernya dan koleksi (`folder.bru`, `collection.bru`)
  ditambahkan saat dikirim, dengan header permintaan sendiri yang menang.
- *Isi*: jenisnya -- tidak ada, JSON, teks, XML, formulir URL-encoded, atau formulir multipart -- dan teksnya, di editor,
  atau field-fieldnya. Field multipart yang nilainya `@file(path)` mengirim berkas itu.
- *Autentikasi*: tidak ada, *inherit* (milik folder atau koleksi), Basic, Bearer, kunci API di header atau di kueri,
  atau client credentials OAuth2, yang tokennya diambil sekali dan disimpan sampai kedaluwarsa.
- *Variabel*: variabel permintaan itu sendiri.

Pada halaman berisi baris, `Ins` menambah baris, `Enter` mengeditnya, `Del` menghapusnya, dan `Space` mengalihkannya
antara dikirim dan disimpan tetapi tidak dikirim, seperti tombol-tombol di samping daftar.

Di bawah halaman-halaman itu ada apa yang kembali: status, waktu yang dibutuhkan dan ukurannya, lalu isi -- JSON diberi
indentasi dan warna, Markdown dan HTML ditampilkan seperti `F3` menampilkannya -- dan header. Variabel yang tidak diatur
di mana pun disebutkan namanya di samping lingkungan, dan dikirim apa adanya seperti tertulis.

| Tombol | Fungsinya |
|---|---|
| `Ctrl+Enter` | Mengirim permintaan. *Permintaan > Hentikan* menghentikannya |
| `F2` | Menyimpan permintaan ke berkas `.bru`-nya. Permintaan yang belum pernah disimpan menanyakan nama |
| `F3` | Isi respons di jendela penampil |
| `Shift+F3` | Isi JSON sebagai pohon data `F3` |
| `Shift+F2` | Menyimpan isi respons ke sebuah berkas |

*Permintaan > Salin sebagai cURL* menaruh permintaan di papan klip sebagai perintah `curl`, dengan variabelnya terisi
dan autentikasinya ditambahkan. Menyimpan mempertahankan apa yang tidak ditampilkan jendela: koleksi yang dibuat di
Bruno tetap memiliki skrip dan tesnya, yang tidak dijalankan oleh klien API.

## Variabel dan lingkungan

`{{name}}` di URL, header, field, atau isi diisi saat permintaan dikirim, dari yang pertama di antara berikut yang
mengaturnya: variabel permintaan itu sendiri, variabel folder-foldernya (yang terdekat lebih dulu), lingkungan yang
dipilih, lalu variabel koleksi itu sendiri. `{{process.env.NAME}}` membaca berkas `.env` di samping `bruno.json`, lalu
lingkungan Navigator sendiri.

*Lingkungan...* mendaftar lingkungan koleksi (`environments/NAME.bru`) dan variabel masing-masing. Variabel yang
ditandai *Rahasia* menyimpan nilainya di keyring desktop, tidak pernah di berkas: berkas hanya menyebut namanya,
sehingga koleksi dapat dibagikan tanpa kata sandi dan tokennya. Tanpa keyring, taruh nilai rahasia di berkas `.env`
dengan nama yang sama.

## Riwayat

Setiap permintaan yang dikirim disimpan bersama apa yang diterimanya. *Riwayat...* mendaftarnya; filter hanya
menyisakan baris yang memuat apa yang diketik di dalamnya. `Enter` membuka permintaan seperti saat dikirim, belum
disimpan, dengan jawabannya ditampilkan; `F3` menampilkan jawabannya; `Del` menghapus entri itu. *Hapus riwayat*, di halaman
*Mulai* pada *Opsi > Pengaturan*, mengosongkannya setiap kali mulai, seperti riwayat Navigator sendiri.

## Di panel

Kolom *Metode*, bila dicentang di *Atur Kolom*, menampilkan metode setiap permintaan di samping namanya. Klik kanan
pada berkas `.bru` menawarkan *Buka di klien API* dan *Salin sebagai cURL*, permintaan sebagaimana tertulis.

## Pengaturan

*Opsi > Pengaturan > Klien API* berisi batas waktu, apakah pengalihan diikuti dan sertifikat diperiksa, isi terbesar
yang dibaca, berapa banyak permintaan yang disimpan riwayat, dan apakah `Enter` pada berkas `.bru` membukanya di sini.
Plugin ini memerlukan `httpx`; tanpanya tidak ada yang dikirim, dan jendela permintaan menyebutkan apa yang perlu dipasang.
