# Kalkulator

`Ctrl+F6`, atau *Utilitas > Kalkulator*, membuka kalkulator. Anda mengetik ekspresi pada barisnya, dan nilainya
dihitung selagi Anda mengetik. `Enter` mengevaluasinya: ekspresi masuk ke riwayat baris itu dan nilainya
dibiarkan terpilih, sehingga sebuah angka memulai perhitungan baru dan sebuah operator melanjutkan dari nilai
tersebut.

![Wajah Sederhana kalkulator, dengan sebuah ekspresi pada barisnya dan nilainya di bawahnya](shots/calculator.svg)

## Empat wajah

Kalkulator memiliki empat wajah, yang dipilih dari bilah di bagian atasnya, dari menu *Kalkulator*, atau dengan
menekan `Ctrl+F6` lagi untuk berpindah ke wajah berikutnya. Kalkulator mengingat wajah yang terakhir Anda pakai.

- *Sederhana* adalah kalkulator saku: angka dan empat operasi hitung.
- *Klasik* menampilkan nilai dalam lima bentuk sekaligus: desimal, heksadesimal, biner, oktal dan notasi ilmiah.
- *Ilmiah* menambahkan fungsi, pilihan satuan sudut, memori dan jawaban terakhir.
- *Pemrograman* bekerja dengan bilangan bulat berukuran tertentu, dalam empat basis.

Pada *Sederhana*, *Ilmiah* dan *Pemrograman*, papan tombol di bawah baris mengetik ke dalamnya, seperti halnya
papan ketik. Tombol fungsi membungkus angka sebelum kursor: `9` lalu `√` menghasilkan `SQRT(9)`.

## Ekspresi

| Anda menulis | Artinya |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Angka |
| `$FF`, `0FFh`, `0x1F` | Angka heksadesimal |
| `101b`, `0b101` | Angka biner |
| `17o` | Angka oktal |
| `+`, `-`, `*`, `/` | Empat operasi hitung |
| `^` | Pangkat: `2^10` |
| `%` | Sisa pembagian dua bilangan bulat |
| `&`, `\|`, `\`, `~` | Bitwise and, or, exclusive or, dan not |
| `<<`, `>>` | Geser bit |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Perbandingan, yang menghasilkan 1 atau 0 |
| `&&`, `\|\|` | And, or dari dua nilai kebenaran |
| `(`, `)` | Tanda kurung |
| `PI` | Bilangan π |

Huruf besar dan huruf kecil dianggap sama. Perkalian dan pembagian didahulukan daripada penjumlahan dan
pengurangan, dan pangkat didahulukan daripada semuanya.

Fungsinya adalah `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (kuadrat), `SQRT` (akar kuadrat), `LN`, `LG`
(logaritma basis sepuluh), `EXP`, `SIGN`, dan `IF(condition, a, b)`, yang bernilai `a` bila kondisinya benar dan
`b` bila tidak.

## Klasik

![Wajah Klasik: ekspresi 2*(3+4) dan nilainya 14 dalam bentuk desimal, heksadesimal, biner, oktal dan eksponen, dengan Salin sbg memilih bentuk yang disalin](shots/calculator-classic.svg)

Kelima baris menampilkan nilai dalam setiap bentuk; angka yang tidak bulat menampilkan bagian bulatnya dalam
heksadesimal, biner dan oktal.

- *Hitung* menghitung ekspresi, seperti `Enter`.
- *Salin sbg* memilih bentuknya, dan *Salin* menaruh nilai di papan klip dalam bentuk itu.
- *Tutup* menutup kalkulator.

## Ilmiah

![Wajah Ilmiah: sqrt(2)*sin(45) dihitung dalam derajat menjadi 1, dengan Deg, Rad dan Grad serta papan tombol fungsi](shots/calculator-scientific.svg)

- *Deg*, *Rad* dan *Grad* memilih satuan yang diterima dan dihasilkan fungsi trigonometri.
- Fungsi tambahan: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, dan `!` setelah angka untuk faktorialnya. `E` adalah bilangan e.
- `ANS`, atau tombol *Ans*, adalah nilai terakhir yang dievaluasi.
- Tombol memori: *MS* menyimpan nilai, *MR* memanggilnya kembali, *M+* dan *M−* menambahkan ke dan mengurangkan
  dari nilai itu, dan *MC* mengosongkannya.
- *2nd* dan *hyp* mengubah apa yang diketik tombol fungsi: fungsi invers, dan fungsi hiperbolik.

## Pemrograman

![Wajah Pemrograman: 255*3+1 ditampilkan sebagai 2FE, 766, 1 376 dan 10 1111 1110 dalam empat basis, ukuran word, Bertanda, dan papan tombol digit hex serta operasi bit](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* dan *BIN* memilih basis tempat Anda mengetik angka. Nilainya ditampilkan dalam keempatnya.
- *QWORD*, *DWORD*, *WORD* dan *BYTE* memilih ukuran bilangan: 64, 32, 16 atau 8 bit. Hasil yang tidak muat
  dipotong ke ukuran itu.
- *Bertanda* membaca bilangan sebagai bertanda. Jika tidak dicentang, bilangan tidak pernah negatif.
- Pembagian menghasilkan bilangan bulat.
- Operasi juga dapat ditulis sebagai kata: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`,
  `SAR`, `ROL` dan `ROR`.
- *Papan bit*, di menu *Kalkulator*, menampilkan 64 bit sebagai pengganti tombol. Klik atau `Space` membalik
  sebuah bit.

## Tombol

| Tombol | Fungsinya |
|---|---|
| `Enter` | Evaluasi |
| `Ctrl+F6` | Wajah berikutnya |
| `Ctrl+1` sampai `Ctrl+4` | Sederhana, Klasik, Ilmiah, Pemrograman, bila terminal mengirim tombol-tombol ini |
| `Down` pada baris | Riwayat ekspresi |
| `Esc` | Menutup kalkulator |
