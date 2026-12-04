# Kalkulator

`Ctrl+F6`, atau *Utiliti > Kalkulator*, membuka kalkulator. Anda menaip ungkapan pada baris, dan nilainya dikira
semasa anda menaip. `Enter` menilainya: ungkapan itu masuk ke sejarah baris dan nilainya dibiarkan terpilih, jadi
digit memulakan pengiraan baharu dan operator menyambung daripada nilai itu.

![Muka Ringkas kalkulator, dengan satu ungkapan pada barisnya dan nilai di bawahnya](shots/calculator.svg)

## Empat muka

Kalkulator mempunyai empat muka, dipilih daripada jalur di bahagian atasnya, daripada menu *Kalkulator*, atau
dengan menekan `Ctrl+F6` sekali lagi untuk ke muka seterusnya. Ia mengingati muka yang anda gunakan terakhir.

- *Ringkas* ialah kalkulator saku: digit dan empat operasi.
- *Klasik* memaparkan nilai dalam lima bentuk serentak: perpuluhan, heksadesimal, binari, oktal dan notasi
  saintifik.
- *Saintifik* menambah fungsi, pilihan unit sudut, memori dan jawapan terakhir.
- *Pengaturcaraan* bekerja dengan nombor bulat bersaiz tertentu, dalam empat asas.

Dalam *Ringkas*, *Saintifik* dan *Pengaturcaraan*, satu pad kekunci di bawah baris menaip ke dalamnya, seperti
papan kekunci. Kekunci fungsi membalut nombor sebelum kursor: `9` kemudian `√` memberikan `SQRT(9)`.

## Ungkapan

| Anda tulis | Maksudnya |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Nombor |
| `$FF`, `0FFh`, `0x1F` | Nombor heksadesimal |
| `101b`, `0b101` | Nombor binari |
| `17o` | Nombor oktal |
| `+`, `-`, `*`, `/` | Empat operasi |
| `^` | Kuasa: `2^10` |
| `%` | Baki pembahagian dua nombor bulat |
| `&`, `\|`, `\`, `~` | Bitwise dan, atau, eksklusif atau, dan bukan |
| `<<`, `>>` | Anjakan |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Perbandingan, yang memberikan 1 atau 0 |
| `&&`, `\|\|` | Dan, atau bagi dua nilai kebenaran |
| `(`, `)` | Kurungan |
| `PI` | Nombor π |

Huruf besar dan huruf kecil adalah sama. Pendaraban dan pembahagian didahulukan sebelum penambahan dan
penolakan, dan kuasa didahulukan sebelum semuanya.

Fungsinya ialah `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (kuasa dua), `SQRT` (punca kuasa dua), `LN`, `LG`
(logaritma asas sepuluh), `EXP`, `SIGN`, dan `IF(condition, a, b)`, iaitu `a` apabila syarat benar dan `b` jika
tidak.

## Klasik

![Muka Klasik: ungkapan 2*(3+4) dan nilainya 14 dalam bentuk perpuluhan, heksadesimal, binari, oktal dan eksponen, dengan Salin sbg memilih bentuk yang disalin](shots/calculator-classic.svg)

Lima baris memaparkan nilai dalam setiap bentuk; nombor yang tidak bulat memaparkan bahagian bulatnya dalam
heksadesimal, binari dan oktal.

- *Kira* menyelesaikan ungkapan, seperti `Enter`.
- *Salin sbg* memilih bentuk, dan *Salin* meletakkan nilai pada papan keratan dalam bentuk itu.
- *Tutup* menutup kalkulator.

## Saintifik

![Muka Saintifik: sqrt(2)*sin(45) dikira dalam darjah sebagai 1, dengan Deg, Rad dan Grad serta pad kekunci fungsi](shots/calculator-scientific.svg)

- *Deg*, *Rad* dan *Grad* memilih unit yang diambil dan diberikan oleh fungsi trigonometri.
- Lebih banyak fungsi: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, dan `!` selepas nombor untuk faktorialnya. `E` ialah nombor e.
- `ANS`, atau kekunci *Ans*, ialah nilai terakhir yang dinilai.
- Kekunci memori: *MS* menyimpan nilai, *MR* memanggilnya semula, *M+* dan *M−* menambah kepadanya dan menolak
  daripadanya, dan *MC* mengosongkannya.
- *2nd* dan *hyp* menukar apa yang ditaip oleh kekunci fungsi: fungsi songsang, dan fungsi hiperbola.

## Pengaturcaraan

![Muka Pengaturcaraan: 255*3+1 dipaparkan sebagai 2FE, 766, 1 376 dan 10 1111 1110 dalam empat asas, saiz word, Bertanda, dan pad kekunci digit heks dan operasi bit](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* dan *BIN* memilih asas yang anda gunakan untuk menaip nombor. Nilai dipaparkan dalam
  keempat-empatnya.
- *QWORD*, *DWORD*, *WORD* dan *BYTE* memilih saiz nombor: 64, 32, 16 atau 8 bit. Hasil yang tidak muat dipotong
  kepada saiz itu.
- *Bertanda* membaca nombor sebagai bertanda. Jika tidak ditandakan, ia tidak pernah negatif.
- Pembahagian memberikan nombor bulat.
- Operasi juga boleh ditulis sebagai perkataan: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`,
  `SAR`, `ROL` dan `ROR`.
- *Papan bit*, dalam menu *Kalkulator*, memaparkan 64 bit sebagai ganti kekunci. Satu klik atau `Space` membalik
  satu bit.

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| `Enter` | Nilai |
| `Ctrl+F6` | Muka seterusnya |
| `Ctrl+1` hingga `Ctrl+4` | Ringkas, Klasik, Saintifik, Pengaturcaraan, jika terminal menghantar kekunci ini |
| `Down` pada baris | Sejarah ungkapan |
| `Esc` | Tutup kalkulator |
