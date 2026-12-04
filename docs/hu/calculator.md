# A számológép

A `Ctrl+F6` vagy az *Eszközök > Számológép* megnyitja a számológépet. A kifejezést a sorba írja be, és az értéke
gépelés közben kiszámítódik. Az `Enter` kiértékeli: a kifejezés a sor előzményeibe kerül, az érték pedig
kijelölve marad, így egy számjegy új számítást kezd, egy műveleti jel pedig az értékkel folytatja.

![A számológép Egyszerű nézete, a sorban egy kifejezéssel és alatta az értékével](shots/calculator.svg)

## A négy nézet

A számológépnek négy nézete van. A felső sávból, a *Számológép* menüből vagy a `Ctrl+F6` ismételt megnyomásával
lehet a következőre váltani. A számológép megjegyzi, melyik nézetet használta utoljára.

- Az *Egyszerű* egy zsebszámológép: számjegyek és a négy alapművelet.
- A *Klasszikus* egyszerre öt alakban mutatja az értéket: decimálisan, hexadecimálisan, binárisan, oktálisan és
  normálalakban.
- A *Tudományos* függvényeket, a szögegység választását, egy memóriát és az utolsó eredményt adja hozzá.
- A *Programozói* választott méretű egész számokkal dolgozik, négy számrendszerben.

Az *Egyszerű*, a *Tudományos* és a *Programozói* nézetben a sor alatti billentyűzet ugyanúgy ír a sorba, mint a
klaviatúra. Egy függvénybillentyű a kurzor előtti számot veszi körül: a `9`, majd a `√` eredménye `SQRT(9)`.

## Kifejezések

| Amit beír | Ami az |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Számok |
| `$FF`, `0FFh`, `0x1F` | Hexadecimális számok |
| `101b`, `0b101` | Bináris számok |
| `17o` | Oktális szám |
| `+`, `-`, `*`, `/` | A négy alapművelet |
| `^` | Hatványozás: `2^10` |
| `%` | Két egész szám osztásának maradéka |
| `&`, `\|`, `\`, `~` | Bitenkénti és, vagy, kizáró vagy és nem |
| `<<`, `>>` | Biteltolás |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Összehasonlítások, amelyek 1-et vagy 0-t adnak |
| `&&`, `\|\|` | Két igazságérték és, illetve vagy kapcsolata |
| `(`, `)` | Zárójelek |
| `PI` | A π szám |

A kis- és nagybetűk között nincs különbség. A szorzás és az osztás megelőzi az összeadást és a kivonást, a
hatványozás pedig mindegyiket.

A függvények: `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (a négyzet), `SQRT` (a négyzetgyök), `LN`, `LG` (a
tízes alapú logaritmus), `EXP`, `SIGN`, valamint `IF(condition, a, b)`, amely `a`, ha a feltétel igaz, és `b`
egyébként.

## Klasszikus

![A Klasszikus nézet: a 2*(3+4) kifejezés és 14-es értéke decimális, hexadecimális, bináris, oktális és exponenciális alakban, a Másolás választóval, amely megadja, melyik alak kerül a vágólapra](shots/calculator-classic.svg)

Az öt sor az értéket egy-egy alakban mutatja; a nem egész számnak hexadecimálisan, binárisan és oktálisan az
egészrésze látszik.

- A *Kiértékelés* kiszámítja a kifejezést, ahogy az `Enter` is.
- A *Másolás* választó megadja az alakot, a *Másolás* gomb pedig ebben az alakban teszi az értéket a
  vágólapra.
- A *Bezárás* bezárja a számológépet.

## Tudományos

![A Tudományos nézet: sqrt(2)*sin(45) fokban kiszámítva 1, a Fok, Radián és Gradián választóval és a függvények billentyűzetével](shots/calculator-scientific.svg)

- A *Fok*, a *Radián* és a *Gradián* választja ki, milyen egységben kapják és adják vissza a szöget a
  trigonometrikus függvények.
- További függvények: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, valamint a szám után írt `!` a faktoriálisához. Az `E` az e szám.
- Az `ANS` vagy az *Ans* billentyű az utoljára kiértékelt érték.
- A memóriabillentyűk: az *MS* eltárolja az értéket, az *MR* visszahívja, az *M+* és az *M−* hozzáad, illetve
  kivon belőle, az *MC* pedig törli.
- A *2nd* és a *hyp* megváltoztatja, mit írnak a függvénybillentyűk: az inverz, illetve a hiperbolikus
  függvényeket.

## Programozói

![A Programozói nézet: a 255*3+1 értéke 2FE, 766, 1 376 és 10 1111 1110 alakban a négy számrendszerben, a szóméret, az Előjeles jelölőnégyzet, valamint a hexadecimális számjegyek és bitműveletek billentyűzete](shots/calculator-programming.svg)

- A *HEX*, a *DEC*, az *OCT* és a *BIN* választja ki, milyen számrendszerben írja be a számokat. Az érték
  mind a négyben látszik.
- A *QWORD*, a *DWORD*, a *WORD* és a *BYTE* választja ki a szám méretét: 64, 32, 16 vagy 8 bit. Az az eredmény,
  amely nem fér bele, erre a méretre csonkolódik.
- Az *Előjeles* előjeles számként értelmezi a számot. Bejelölés nélkül a szám sosem negatív.
- Az osztás egész számot ad.
- A műveletek szavakkal is írhatók: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`, `SAR`, `ROL`
  és `ROR`.
- A *Számológép* menü *Bitváltó billentyűzet* menüpontja a billentyűk helyén a 64 bitet mutatja. Egy kattintás
  vagy a `Space` átfordít egy bitet.

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| `Enter` | Kiértékel |
| `Ctrl+F6` | A következő nézet |
| `Ctrl+1` – `Ctrl+4` | Egyszerű, Klasszikus, Tudományos, Programozói, ahol a terminál elküldi ezeket a billentyűket |
| `Down` a sorban | A kifejezések előzményei |
| `Esc` | Bezárja a számológépet |
