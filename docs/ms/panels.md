# Panel

Pengurus fail menunjukkan dua panel bersebelahan, masing-masing menyenaraikan fail satu direktori. Salah satunya aktif:
ia mempunyai bar kursor, dan arahan berfungsi pada failnya serta biasanya menawarkan direktori panel satu lagi sebagai tempat
untuk meletakkan hasil.

![Panel: direktori dahulu, kemudian fail dengan saiznya, dan tiga baris tentang fail di bawah kursor](shots/panel.svg)

## Bergerak

| Kekunci | Fungsinya |
|---|---|
| `Tab` | Beralih ke panel satu lagi |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Gerakkan kursor |
| `Enter` | Masuk ke direktori atau arkib, jalankan program, atau buka fail |
| `Backspace`, `Ctrl+PgUp` | Pergi ke direktori induk |
| `Ctrl+\` | Pergi ke direktori akar |
| `Ctrl+R` | Baca direktori sekali lagi |
| `Alt+Backspace` | Senaraikan direktori yang pernah anda masuki |
| `Alt+=` | Tunjukkan direktori yang sama dalam panel satu lagi |
| `Ctrl+U` | Tukar ganti kedua-dua panel |

Menaip huruf menulis pada baris arahan di bawah panel; lihat [baris arahan](console.md).

Panel membaca semula direktorinya dengan sendiri apabila ada sesuatu yang berubah di dalamnya.

## Paparan

`Ctrl+Y` bergilir melalui tiga paparan panel:

![Panel dalam paparan terperinci: nama, saiz, atribut dan tarikh setiap fail dalam lajur](shots/panel-detailed.svg)

- *Ringkas*: nama dan saiz.
- *Terperinci*: nama dengan saiz, atribut, pemilik dan tarikh dalam lajur. `Alt+K` memilih lajur.
- *Senarai*: nama sahaja, dalam beberapa lajur.

Dalam paparan ringkas dan terperinci, `Left` dan `Right` menskrol nama yang panjang. Dalam paparan terperinci, klik pada tajuk
lajur mengisih mengikut lajur itu, dan klik kedua membalikkan susunan.

`Ctrl+H` menunjukkan atau menyembunyikan fail tersembunyi, dan `Alt+I` menunjukkan atau menyembunyikan baris di bawah senarai.

## Pengisihan

`Alt+B` memilih susunan panel: mengikut nama, sambungan, saiz, masa, atribut, pemilik atau jenis, masing-masing dalam mana-mana
arah, atau tanpa isihan. Direktori disenaraikan sebelum fail.

## Menandakan fail

Arahan berfungsi pada fail bertanda, atau pada fail di bawah kursor apabila tiada yang bertanda.

| Kekunci | Fungsinya |
|---|---|
| `Ins`, atau `Space` dengan baris arahan kosong | Tandakan atau nyahtandakan fail dan turun satu baris |
| `Gray +` | Tandakan fail yang sepadan dengan topeng |
| `Gray -` | Nyahtandakan fail yang sepadan dengan topeng |
| `Gray *` | Balikkan tanda |
| `Ctrl+A` | Tandakan semuanya |

Dengan tetikus, butang tengah menandakan fail, dan menyeret dengannya menandakan setiap fail yang dilalui. `Shift` atau `Ctrl`
dengan klik kiri menandakan dari kursor hingga fail yang diklik.

Baris di bawah senarai menyatakan berapa banyak fail yang bertanda dan jumlah saiznya.

## Carian pantas

`Ctrl+S` memulakan carian mengikut nama: taip huruf pertama dan kursor pergi ke nama pertama yang bermula dengannya.
`Ctrl+S` sekali lagi pergi ke nama seterusnya. `Esc` menamatkan carian; mana-mana kekunci lain menamatkannya dan melakukan apa yang biasa dilakukannya,
jadi `Enter` terus masuk ke direktori yang ditemui.

## Menyalin melalui papan keratan

`Ctrl+C` menyalin pemilihan dan `Ctrl+X` memotongnya; `Ctrl+V` dalam direktori lain menampal fail di sana, dengan bertanya
seperti [Salin dan alih](file-operations.md#salin-dan-alih). `Esc` melupakan fail itu. Kekunci ini berfungsi pada panel
apabila baris arahan kosong.

## Sebelah satu lagi

Sebelah yang tidak aktif boleh menunjukkan sesuatu yang lain di tempat panel:

| Kekunci | Apa yang ditunjukkannya |
|---|---|
| `Ctrl+T` | Pepohon direktori |
| `Ctrl+Q` | Lihat pantas fail di bawah kursor |
| `Ctrl+L` | [Maklumat](#panel-maklumat) tentang direktori, cakera dan fail di bawah kursor |

Kekunci yang sama mengembalikan panel. `Ctrl+F1` dan `Ctrl+F2` menyembunyikan sebelah kiri dan sebelah kanan, `Ctrl+P` menyembunyikan
sebelah yang tidak aktif, dan `Alt+Left` serta `Alt+Right` menggerakkan pembahagi antara kedua-dua sebelah.

`Alt+F12` beralih ke lajur Miller: sebaris lajur sempit, satu untuk setiap direktori di sepanjang laluan, dengan pratonton
apa yang ada di bawah kursor.

![Lajur Miller: direktori src, direktori navkit di dalamnya dengan widget.py di bawah kursor, dan permulaan teks widget.py](shots/miller.svg)

## Panel maklumat

`Ctrl+L` meletakkan maklumat tentang panel aktif di tempat panel satu lagi, dan `Ctrl+L` sekali lagi mengembalikan
panel. Ia mengikut panel aktif semasa anda bergerak:

![Panel maklumat: direktori dan jumlahnya, fail di bawah kursor dengan jenis, saiz, masa, atribut, pemilik dan pautannya, saiz cakera, ruang kosong dan labelnya, serta memori](shots/info-panel.svg)

- nama direktori, dan berapa banyak fail yang dimuatkannya serta saiznya;
- fail di bawah kursor: jenis, saiz, masa, atribut, pemilik, bilangan pautan dan inode. Gambar, bunyi, video, PDF dan
  program mendapat lebih: saiznya dalam piksel, tempoh, strim, halaman atau pustaka yang diperlukan
  program. Maklumat bunyi atau video memerlukan `ffprobe` FFmpeg;
- sistem fail tempat direktori berada: saiznya, ruang kosong, dan peranti atau labelnya. Pada pelayan,
  pelayan dan cara sambungan dibuat; dalam arkib, arkib itu;
- memori komputer, apa yang masih boleh digunakan oleh program, dan apa yang diambil oleh Navigator sendiri;
- fail maklumat direktori, `DirInfo` atau `File_ID.DIZ`, apabila ada.

Apabila ada lebih daripada yang muat, `Tab` memindahkan papan kekunci ke dalamnya untuk menskrolnya dengan anak panah, `PgUp` dan `PgDn`;
roda tetikus juga menskrolnya. Halaman [Panel info](settings.md#panel-info) dalam tetapan memilih baris
yang dipaparkan.

## Lebih daripada satu pengurus fail

`Ctrl+F3` membuka satu lagi tetingkap pengurus fail. Lihat [Tetingkap](windows.md) untuk berpindah antara tetingkap.

## Topeng fail

Beberapa kotak menerima topeng fail. Topeng ialah satu atau lebih corak yang dipisahkan dengan `;`, dengan `*` mewakili sebarang teks dan
`?` mewakili mana-mana satu aksara. Corak yang bermula dengan `-` mengecualikan apa yang dipadankannya, dan corak terakhir yang
sepadan dengan nama yang menentukan: `*;-*.bak` ialah setiap fail kecuali sandaran.

## Pilihan panel

`Alt+S`, atau *Panel > Tetapan Panel*, menetapkan cara panel aktif menyenaraikan failnya. Pilihan yang sama untuk setiap panel baharu
ada pada halaman *Lalai panel* dalam [tetapan](settings.md#lalai-panel).

- *Isih menurut* memilih susunan: mengikut nama, sambungan, saiz, masa, atribut, pemilik atau jenis, atau tanpa isihan. *Susunan
  songsang* membalikkannya.
- *Saiz direktori* mengira saiz setiap direktori dan menunjukkannya.
- *Fail semasa*, *Fail dipilih*, *Jumlah* dan *Ruang kosong* memilih baris yang ditunjukkan di bawah senarai.
- *Serlah fail* mewarnakan fail mengikut jenisnya.
- *Boleh laku dahulu* dan *Arkib dahulu* menyenaraikan fail tersebut sebelum yang lain.
- *Mask fail* mengehadkan panel kepada fail yang sepadan dengan [topeng](#topeng-fail).

## Penapis

`Alt+Del`, atau *Panel > Pemilihan > Penapis lanjutan*, memilih fail yang ditunjukkan panel mengikut sambungannya. Kotak
menyenaraikan `*` dan satu topeng bagi setiap sambungan yang ditemui dalam direktori.

![Kotak Penapis: satu topeng bagi setiap sambungan dalam direktori, dua daripadanya ditandakan](shots/filter.svg)

- `Space` atau `Ins` menandakan topeng dan bergerak ke yang seterusnya. `+` menandakan kesemuanya, `-` tiada satu pun, dan `*` membalikkan tanda.
- *Paparkan* menjadikan panel menunjukkan topeng yang ditandakan, atau yang di bawah kursor apabila tiada yang ditandakan.
- *Sembunyi* menjadikan panel tidak menyertakannya.
- *Tutup* menutup kotak. Ia kekal terbuka selepas *Paparkan* dan *Sembunyi*, jadi anda boleh terus memilih.

Memilih `*` menunjukkan semuanya semula.

## Cari fail

`Alt+F7`, atau *Fail > Cari*, mencari fail mengikut nama dan mengikut kandungannya.

![Kotak Cari Fail: topeng fail, teks yang dicari, pilihan dan skop](shots/find-file.svg)

- *Mask fail* ialah nama yang dicari. Perkataan biasa tanpa `*` dan tanpa titik mencari setiap nama yang bermula dengannya.
- *Teks dicari* mengehadkan carian kepada fail yang mengandungi teks itu. Biarkan kosong untuk mencari mengikut nama sahaja.

### Pilihan

- *Carian lanjutan* turut menggunakan had yang ditetapkan dengan butang *Lanjutan*.
- *Sensitif huruf besar* membezakan huruf besar daripada huruf kecil dalam teks.
- *Carian rekursif* mencari dalam subdirektori juga.
- *Kata penuh* melangkau teks yang menjadi sebahagian daripada perkataan yang lebih panjang.
- *Ungkapan nalar* membaca teks sebagai ungkapan nalar, yang dipadankan merentas baris.

### Skop

- *Seluruh cakera* mencari di seluruh cakera tempat panel berada.
- *Direktori semasa* mencari dalam direktori panel.
- *Semua pemacu* mencari di setiap cakera.

### Hasil

Fail yang ditemui disenaraikan dalam panel, bertajuk *Cari* dan topengnya. Anda boleh memapar, menyunting, menyalin dan memadamnya
di situ seperti fail lain; baris di bawah panel menyatakan direktori mana setiap satu berada. `Enter` pada `..` kembali
ke direktori tempat anda mencari.

### Carian lanjutan

Butang *Lanjutan* menetapkan had yang terpakai semasa *Carian lanjutan* ditandakan:

- *Tarikh selepas* dan *Tarikh sebelum* mengehadkan fail mengikut masa ia diubah. Tarikh ditulis
  tahun-bulan-hari, seperti `2026-01-31`.
- *Saiz lebih daripada* dan *Saiz kurang daripada* mengehadkannya mengikut saiz.
- *Jenis* mengehadkannya kepada fail boleh laku, pautan simbolik, fail tersembunyi, fail baca sahaja, atau pautan rosak.

*Kosongkan* membuang setiap had.

### Ganti dalam fail

`Alt+Shift+F7` membuka kotak yang sama dengan satu baris lagi, *Ganti dengan*. Ia mencari fail dengan cara yang sama dan
menggantikan teks dalam setiap satu daripadanya.

## Cipta fail senarai

`Alt+L`, atau *Panel > Cipta fail senarai*, menulis nama fail bertanda ke dalam fail teks.

![Kotak Cipta Fail Senarai: nama senarai, tindakan bagi setiap fail dan dua pilihan](shots/make-list.svg)

- *Nama fail* ialah fail yang hendak ditulis. Jika ia sudah ada, anda ditanya sama ada hendak menggantikannya atau menokok pada hujungnya.
- *Tindakan*, apabila diisi, menjadikan senarai itu skrip: satu baris bagi setiap fail, dengan nama fail dimasukkan ke dalam
  teks yang anda berikan. Beberapa baris bagi setiap fail dipisahkan dengan `;`.
- *Simpan laluan ke fail senarai* menulis laluan penuh setiap fail, bukan namanya sahaja.
- *Tentukan automatik perlunya laluan* menulis laluan hanya untuk fail yang tidak berada dalam direktori fail senarai
  itu sendiri.

Dalam tindakan, yang berikut mewakili bahagian nama setiap fail:

| Anda tulis | Ia menjadi |
|---|---|
| `!` | Nama tanpa sambungannya |
| `.!` | Sambungan, dengan titiknya |
| `!\` | Direktori fail, berakhir dengan `/` |
| `!/` | Direktori fail, tanpa `/` terakhir |
| `!!` | Satu `!` |

Tindakan tanpa mana-mana daripada ini akan ditambah nama fail pada hujungnya: `cp` menjadi `cp name`.

## Pilih kumpulan

`Gray +` menandakan fail panel yang sepadan dengan [topeng fail](#topeng-fail), dan `Gray -` menyahtandakannya. Ia
juga *Pilih kumpulan* dan *Nyahpilih kumpulan* dalam menu *Panel*.

![Kotak Pilih, dengan topeng fail dan pilihan Mask kecuali](shots/select-group.svg)

*Mask kecuali* membalikkan topeng: fail yang tidak dipadankannya ditandakan atau dinyahtandakan.

## Tetapan lajur

`Alt+K`, atau *Panel > Tetapan lajur*, memilih apa yang ditunjukkan paparan terperinci di sebelah setiap nama: *Saiz*, *Atribut*,
*Pautan*, *Pemilik* dan *Tarikh*.

![Kotak Tetapan Lajur, dengan Saiz dan Tarikh ditandakan](shots/columns-setup.svg)

- *OK* menunjukkan lajur yang ditandakan.
- *Ringkas* menunjukkan nama sahaja.
- *Lengkap* menunjukkan setiap lajur kecuali *Pautan*.

Lajur yang dimulakan oleh panel baharu ada pada halaman [Lajur](settings.md#lajur) dalam tetapan.

## Cari pendua

*Panel > Cari pendua* mencari di bawah direktori panel untuk fail dengan kandungan yang sama dan menyenaraikannya dalam
panel, seperti carian.

![Kotak Cari pendua: topeng fail untuk gambar, saiz minimum, dan Cari di subdirektori ditandakan](shots/find-duplicates.svg)

- *Mask fail* memilih fail yang dibandingkan.
- *Saiz minimum* tidak menyertakan fail yang lebih kecil.
- *Cari di subdirektori* mencari dalam direktori di bawahnya juga.

Kumpulan yang paling membazir ruang datang dahulu, dan fail dalam satu kumpulan kekal bersama walau bagaimana panel
diisih. Tiada apa yang ditandakan: tandakan salinan yang tidak anda mahu dan padamkannya dengan `F8`. Pautan simbolik
dilangkau, dan dua nama pautan keras bagi satu fail tidak dikira sebagai pendua.

## Arahan ke panel

`Alt+Y`, atau *Panel > Arahan ke panel*, menjalankan arahan shell dalam direktori panel dan menyenaraikan fail yang
dicetaknya, satu nama fail satu baris, sebagai senarai panel. Ia untuk arahan yang menjawab "fail mana?":

![Kotak Arahan ke panel dengan git ls-files --modified ditaip](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Baris arahan yang bermula dengan `|` melakukan perkara yang sama tanpa kotak.

## Sejarah direktori

`Alt+BkSp`, atau *Panel > Sejarah direktori*, menyenaraikan direktori yang pernah dituju panel, yang terakhir dahulu.
*Ke sana* membuka yang di bawah kursor dalam panel aktif, dan *Padam catatan* membuangnya daripada senarai.

![Kotak Sejarah Direktori: tujuh direktori, yang terakhir dilawati dahulu, serta butang Ke sana, Padam catatan dan Batal](shots/directory-history.svg)

## Mengingat direktori

*Panel > Ingat untuk direktori ini* menyimpan susunan isihan, paparan dan mask fail yang ditunjukkan panel sekarang, dan
menggunakannya setiap kali panel berada dalam direktori itu. *Juga untuk subdirektorinya* menunjukkan setiap direktori di bawahnya
dengan cara yang sama, melainkan ada yang diingat untuk dirinya sendiri.

*Senarai direktori yang diingat* menunjukkan direktori yang diingat. `Enter` pergi ke satu daripadanya, dan `Del` melupakannya.
