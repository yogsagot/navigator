# Hesap makinesi

`Ctrl+F6` ya da *Araçlar > Hesap* hesap makinesini açar. Satıra bir ifade yazarsınız ve değeri siz yazarken
hesaplanır. `Enter` ifadeyi değerlendirir: ifade satırın geçmişine girer ve değer seçili bırakılır; böylece bir rakam
yeni bir hesaplama başlatır, bir işleç ise değerden devam eder.

![Hesap makinesinin Basit yüzü, satırında bir ifade ve altında değeri](shots/calculator.svg)

## Dört yüz

Hesap makinesinin dört yüzü vardır; üstündeki şeritten, *Hesap* menüsünden ya da bir sonrakine geçmek için `Ctrl+F6`
tuşuna yeniden basarak seçilir. En son kullandığınız yüzü hatırlar.

- *Basit* bir cep hesap makinesidir: rakamlar ve dört işlem.
- *Klasik* değeri aynı anda beş biçimde gösterir: onluk, onaltılık, ikilik, sekizlik ve bilimsel gösterim.
- *Bilimsel* işlevler, bir açı birimi seçimi, bir bellek ve son yanıtı ekler.
- *Programcı* seçilen boyutta tam sayılarla, dört tabanda çalışır.

*Basit*, *Bilimsel* ve *Programcı* yüzlerinde satırın altındaki bir tuş takımı, klavyenin yaptığı gibi satıra yazar.
Bir işlev tuşu, imleçten önceki sayıyı sarar: `9` ve ardından `√`, `SQRT(9)` verir.

## İfadeler

| Yazdığınız | Ne olduğu |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Sayılar |
| `$FF`, `0FFh`, `0x1F` | Onaltılık sayılar |
| `101b`, `0b101` | İkilik sayılar |
| `17o` | Sekizlik bir sayı |
| `+`, `-`, `*`, `/` | Dört işlem |
| `^` | Üs alma: `2^10` |
| `%` | İki tam sayının bölümünden kalan |
| `&`, `\|`, `\`, `~` | Bit düzeyinde ve, veya, özel veya ve değil |
| `<<`, `>>` | Kaydırmalar |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | 1 ya da 0 veren karşılaştırmalar |
| `&&`, `\|\|` | İki doğruluk değerinin ve'si, veya'sı |
| `(`, `)` | Parantezler |
| `PI` | π sayısı |

Büyük ve küçük harfler aynıdır. Çarpma ve bölme toplama ve çıkarmadan, üs alma ise hepsinden önce gelir.

İşlevler şunlardır: `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (kare), `SQRT` (karekök), `LN`, `LG` (on tabanında
logaritma), `EXP`, `SIGN` ve koşul doğruysa `a`, değilse `b` olan `IF(condition, a, b)`.

## Klasik

![Klasik yüz: 2*(3+4) ifadesi ve değeri 14 onluk, onaltılık, ikilik, sekizlik ve üstel biçimde; Kopya hangisinin kopyalanacağını seçiyor](shots/calculator-classic.svg)

Beş satır değeri her biçimde gösterir; tam olmayan bir sayı, onaltılık, ikilik ve sekizlik biçimde tam kısmını
gösterir.

- *Hesapla*, ifadeyi `Enter` gibi hesaplar.
- *Kopya* biçimi seçer, *Kopyala* da değeri o biçimde panoya koyar.
- *Kapat* hesap makinesini kapatır.

## Bilimsel

![Bilimsel yüz: sqrt(2)*sin(45) derece cinsinden 1 olarak hesaplanmış; Derece, Radyan ve Grad ile işlev tuş takımı](shots/calculator-scientific.svg)

- *Derece*, *Radyan* ve *Grad*, trigonometrik işlevlerin aldığı ve verdiği birimi seçer.
- Diğer işlevler: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT` ve bir sayının faktöriyeli için ondan sonra `!`. `E`, e sayısıdır.
- `ANS` ya da *Ans* tuşu, en son hesaplanan değerdir.
- Bellek tuşları: *MS* değeri saklar, *MR* geri çağırır, *M+* ve *M−* ona ekler ve ondan çıkarır, *MC* de onu
  temizler.
- *2nd* ve *hyp*, işlev tuşlarının yazdığını değiştirir: ters işlevler ve hiperbolik olanlar.

## Programcı

![Programcı yüzü: 255*3+1, dört tabanda 2FE, 766, 1 376 ve 10 1111 1110 olarak gösteriliyor; sözcük boyutu, İşaretli ve onaltılık rakam ile bit işlemleri tuş takımı](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* ve *BIN*, sayıları hangi tabanda yazacağınızı seçer. Değer dördünde de gösterilir.
- *QWORD*, *DWORD*, *WORD* ve *BYTE* sayının boyutunu seçer: 64, 32, 16 ya da 8 bit. Sığmayan bir sonuç o boyuta
  kesilir.
- *İşaretli*, sayıyı işaretli olarak okur. İşaretli değilken sayı asla negatif olmaz.
- Bölme bir tam sayı verir.
- İşlemler sözcük olarak da yazılabilir: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`, `SAR`, `ROL`
  ve `ROR`.
- *Hesap* menüsündeki *Bit tuş takımı*, tuşların yerine 64 biti gösterir. Bir tıklama ya da `Space` bir biti
  çevirir.

## Tuşlar

| Tuş | Ne yaptığı |
|---|---|
| `Enter` | Hesapla |
| `Ctrl+F6` | Sonraki yüz |
| `Ctrl+1` - `Ctrl+4` | Basit, Klasik, Bilimsel, Programcı; terminalin bu tuşları gönderdiği yerde |
| Satırda `Down` | İfadelerin geçmişi |
| `Esc` | Hesap makinesini kapat |
