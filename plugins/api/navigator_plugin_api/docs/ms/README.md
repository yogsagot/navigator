# Klien API

![Satu permintaan dalam klien API: kaedah dan URL, persekitaran, halaman-halaman permintaan, dan JSON yang diterima](shots/api-request.svg)

Klien API menghantar permintaan HTTP dan menunjukkan apa yang kembali, seperti Postman dan Bruno. Ia menyimpan permintaan
seperti Bruno: sebuah **koleksi** ialah folder yang mengandungi fail `bruno.json`, dan setiap permintaan ialah fail teks
`.bru` di dalamnya, jadi koleksi boleh dilayari dalam panel, disimpan dalam git dan dibuka dalam Bruno juga.

`Enter` pada fail `.bru` membuka permintaan itu dalam tetingkapnya. *Utiliti > Pemalam > Klien API* mempunyai selebihnya:

| Entri | Fungsinya |
|---|---|
| *Permintaan baharu...* | Permintaan dalam direktori panel, dinamakan dalam kotak. Direktori yang tidak berada dalam mana-mana koleksi dijadikan koleksi |
| *Import cURL...* | Arahan `curl` yang ditampal, dibuka sebagai permintaan baharu |
| *Import Postman...* | Koleksi Postman (v2.1) dijadikan koleksi dalam folder baharu di direktori panel |
| *Import OpenAPI...* | Dokumen OpenAPI 3 (JSON atau YAML) dijadikan koleksi: satu permintaan bagi setiap operasi, satu folder bagi setiap tag, satu persekitaran bagi setiap pelayan |
| *Persekitaran...* | Persekitaran koleksi tempat panel berada |
| *Sejarah...* | Apa yang telah dihantar, yang terbaharu dahulu |

## Tetingkap permintaan

Baris teratas memuatkan kaedah, URL dan *Hantar*; baris di bawahnya, **persekitaran** yang mengisi `{{variables}}`
permintaan. Di bawahnya ialah halaman-halaman permintaan:

- *Parameter*: kueri. Ia mengikut URL, dan URL mengikutnya.
- *Pengepala*: pengepala permintaan itu sendiri. Pengepala folder-foldernya dan koleksi (`folder.bru`,
  `collection.bru`) ditambah semasa dihantar, dengan pengepala permintaan sendiri yang menang.
- *Badan*: jenisnya -- tiada, JSON, teks, XML, borang dikodkan URL atau borang multipart -- dan teksnya, dalam editor,
  atau medan-medannya. Medan multipart yang nilainya `@file(path)` menghantar fail itu.
- *Pengesahan*: tiada, *inherit* (milik folder atau koleksi), Basic, Bearer, kunci API dalam pengepala atau kueri,
  atau client credentials OAuth2, yang tokennya diambil sekali dan disimpan sehingga tamat tempoh.
- *Pembolehubah*: pembolehubah permintaan itu sendiri.

Pada halaman yang terdiri daripada baris, `Ins` menambah satu, `Enter` menyuntingnya, `Del` memadamnya dan `Space`
menukarnya antara dihantar dan disimpan tetapi tidak dihantar, seperti butang di sebelah senarai.

Di bawah halaman-halaman itu ialah apa yang kembali: status, masa yang diambil dan saiz, kemudian badan -- JSON diinden
dan diwarnakan, Markdown dan HTML ditunjukkan seperti `F3` menunjukkannya -- dan pengepala. Pembolehubah yang tidak
ditetapkan di mana-mana dinamakan di sebelah persekitaran, dan dihantar seperti yang ditulis.

| Kekunci | Fungsinya |
|---|---|
| `Ctrl+Enter` | Menghantar permintaan. *Permintaan > Hentikan* menghentikannya |
| `F2` | Menyimpan permintaan ke fail `.bru`-nya. Permintaan yang belum pernah disimpan meminta nama |
| `F3` | Badan respons dalam tetingkap pemapar |
| `Shift+F3` | Badan JSON sebagai pepohon data `F3` |
| `Shift+F2` | Menyimpan badan respons ke fail |

*Permintaan > Salin sebagai cURL* meletakkan permintaan pada papan keratan sebagai arahan `curl`, dengan pembolehubahnya
diisi dan pengesahannya ditambah. Menyimpan mengekalkan apa yang tidak ditunjukkan oleh tetingkap: koleksi yang dibuat
dalam Bruno mengekalkan skrip dan ujiannya, yang tidak dijalankan oleh klien API.

## Pembolehubah dan persekitaran

`{{name}}` dalam URL, pengepala, medan atau badan diisi semasa permintaan dihantar, daripada yang pertama antara berikut
yang menetapkannya: pembolehubah permintaan itu sendiri, pembolehubah folder-foldernya (yang terdekat dahulu),
persekitaran yang dipilih, kemudian pembolehubah koleksi itu sendiri. `{{process.env.NAME}}` membaca fail `.env` di
sebelah `bruno.json`, kemudian persekitaran Navigator sendiri.

*Persekitaran...* menyenaraikan persekitaran koleksi (`environments/NAME.bru`) dan pembolehubah setiap satu.
Pembolehubah yang ditanda *Rahsia* menyimpan nilainya dalam keyring desktop, tidak sekali-kali dalam fail: fail hanya
menamakannya, jadi koleksi boleh dikongsi tanpa kata laluan dan tokennya. Tanpa keyring, letakkan nilai rahsia dalam
fail `.env` di bawah nama yang sama.

## Sejarah

Setiap permintaan yang dihantar disimpan bersama apa yang diterimanya. *Sejarah...* menyenaraikannya; penapis hanya
mengekalkan baris yang mengandungi apa yang ditaip di dalamnya. `Enter` membuka permintaan seperti semasa ia dihantar,
belum disimpan, dengan jawapannya ditunjukkan; `F3` menunjukkan jawapan; `Del` memadam entri itu. *Padam sejarah*, pada halaman
*Mula* dalam *Pilihan > Tetapan*, mengosongkannya pada setiap permulaan, seperti sejarah Navigator sendiri.

## Dalam panel

Lajur *Kaedah*, apabila ditanda dalam *Tetapan Lajur*, menunjukkan kaedah setiap permintaan di sebelah namanya. Klik kanan
pada fail `.bru` menawarkan *Buka dalam klien API* dan *Salin sebagai cURL*, permintaan seperti yang ditulis.

## Tetapan

*Pilihan > Tetapan > Klien API* mempunyai had masa, sama ada ubah hala diikuti dan sijil diperiksa, badan terbesar yang
dibaca, berapa banyak permintaan yang disimpan oleh sejarah, dan sama ada `Enter` pada fail `.bru` membukanya di sini.
Pemalam ini memerlukan `httpx`; tanpanya tiada apa yang dihantar, dan tetingkap permintaan menyatakan apa yang perlu dipasang.
