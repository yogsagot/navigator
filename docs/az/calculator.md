# Kalkulyator

`Ctrl+F6` və ya *Utilitlər > Kalkulyator* kalkulyatoru açır. İfadəni sətirdə yazırsınız, onun qiyməti yazdıqca
hesablanır. `Enter` ifadəni hesablayır: ifadə sətrin tarixçəsinə düşür və qiymət seçilmiş qalır, buna görə rəqəm yeni
hesablamaya başlayır, əməl işarəsi isə qiymətdən davam edir.

![Kalkulyatorun Sadə üzü: sətirdə ifadə və altında onun qiyməti](shots/calculator.svg)

## Dörd üz

Kalkulyatorun dörd üzü var; onlar yuxarıdakı zolaqdan, *Kalkulyator* menyusundan və ya növbətisinə keçmək üçün
`Ctrl+F6`-nı yenidən basmaqla seçilir. Sonuncu istifadə etdiyiniz üzü yadda saxlayır.

- *Sadə* cib kalkulyatorudur: rəqəmlər və dörd əməl.
- *Klassik* qiyməti eyni anda beş formada göstərir: onluq, onaltılıq, ikilik, səkkizlik və elmi yazılış.
- *Elmi* funksiyalar, bucaq vahidinin seçimi, yaddaş və son cavab əlavə edir.
- *Proqramçı* seçilmiş ölçülü tam ədədlərlə dörd əsasda işləyir.

*Sadə*, *Elmi* və *Proqramçı* üzlərində sətrin altındakı düymələr paneli klaviatura kimi sətrə yazır. Funksiya
düyməsi kursordan əvvəlki ədədi əhatə edir: `9`, sonra `√` `SQRT(9)` verir.

## İfadələr

| Yazdığınız | Nə olduğu |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Ədədlər |
| `$FF`, `0FFh`, `0x1F` | Onaltılıq ədədlər |
| `101b`, `0b101` | İkilik ədədlər |
| `17o` | Səkkizlik ədəd |
| `+`, `-`, `*`, `/` | Dörd əməl |
| `^` | Qüvvət: `2^10` |
| `%` | İki tam ədədin bölünməsindən qalıq |
| `&`, `\|`, `\`, `~` | Bitwise və, və ya, xüsusi və ya və yox |
| `<<`, `>>` | Sürüşdürmələr |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | 1 və ya 0 verən müqayisələr |
| `&&`, `\|\|` | İki doğruluq qiymətinin və, və ya əməli |
| `(`, `)` | Mötərizələr |
| `PI` | π ədədi |

Böyük və kiçik hərflər eynidir. Vurma və bölmə toplama və çıxmadan əvvəl, qüvvət isə hamısından əvvəl yerinə
yetirilir.

Funksiyalar bunlardır: `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (kvadrat), `SQRT` (kvadrat kök), `LN`, `LG`
(onluq loqarifm), `EXP`, `SIGN` və `IF(condition, a, b)`; şərt doğrudursa `a`, əks halda `b` verir.

## Klassik

![Klassik üz: 2*(3+4) ifadəsi və onun 14 qiyməti onluq, onaltılıq, ikilik, səkkizlik və üstlü formada, Format hansının kopyalanacağını seçir](shots/calculator-classic.svg)

Beş sətir qiyməti hər formada göstərir; tam olmayan ədədin onaltılıq, ikilik və səkkizlikdə yalnız tam hissəsi
göstərilir.

- *Hesabla* ifadəni `Enter` kimi hesablayır.
- *Format* formanı seçir, *Kopyala* isə qiyməti həmin formada mübadilə buferinə qoyur.
- *Bağla* kalkulyatoru bağlayır.

## Elmi

![Elmi üz: sqrt(2)*sin(45) dərəcə ilə 1 hesablanıb, Deg, Rad və Grad və funksiyalar düymələri](shots/calculator-scientific.svg)

- *Deg*, *Rad* və *Grad* triqonometrik funksiyaların qəbul etdiyi və verdiyi vahidi seçir.
- Daha çox funksiya: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT` və faktorial üçün ədədin ardınca `!`. `E` e ədədidir.
- `ANS` və ya *Ans* düyməsi hesablanmış son qiymətdir.
- Yaddaş düymələri: *MS* qiyməti saxlayır, *MR* onu geri çağırır, *M+* və *M−* ona əlavə edir və ondan çıxır, *MC*
  isə onu təmizləyir.
- *2nd* və *hyp* funksiya düymələrinin yazdığını dəyişir: tərs funksiyaları və hiperbolik funksiyaları.

## Proqramçı

![Proqramçı üz: 255*3+1 dörd əsasda 2FE, 766, 1 376 və 10 1111 1110 kimi göstərilib, söz ölçüsü, İşarəli və onaltılıq rəqəmlər və bit əməlləri düymələri](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* və *BIN* ədədləri hansı əsasda yazdığınızı seçir. Qiymət dördündə də göstərilir.
- *QWORD*, *DWORD*, *WORD* və *BYTE* ədədin ölçüsünü seçir: 64, 32, 16 və ya 8 bit. Sığmayan nəticə həmin ölçüyə
  kəsilir.
- *İşarəli* ədədi işarəli oxuyur. Seçilməyibsə, o heç vaxt mənfi olmur.
- Bölmə tam ədəd verir.
- Əməlləri söz kimi də yazmaq olar: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`, `SAR`, `ROL` və
  `ROR`.
- *Kalkulyator* menyusundakı *Bit çevirmə klaviaturası* düymələrin yerinə 64 biti göstərir. Klik və ya `Space`
  bitı çevirir.

## Düymələr

| Düymə | Nə edir |
|---|---|
| `Enter` | Hesabla |
| `Ctrl+F6` | Növbəti üz |
| `Ctrl+1` - `Ctrl+4` | Sadə, Klassik, Elmi, Proqramçı, terminalın bu düymələri göndərdiyi yerdə |
| Sətirdə `Down` | İfadələrin tarixçəsi |
| `Esc` | Kalkulyatoru bağla |
