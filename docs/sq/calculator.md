# Kalkulatori

`Ctrl+F6`, ose *Mjetet > Kalkulatori*, e hap kalkulatorin. Shkruani një shprehje në rresht dhe vlera e saj llogaritet
ndërsa shkruani. `Enter` e vlerëson: shprehja shkon në historikun e rreshtit dhe vlera mbetet e përzgjedhur, kështu
që një shifër nis një llogaritje të re dhe një operator vazhdon nga vlera.

![Pamja e thjeshtë e kalkulatorit, me një shprehje në rresht dhe vlerën nën të](shots/calculator.svg)

## Katër pamjet

Kalkulatori ka katër pamje, që zgjidhen nga shiriti në krye të tij, nga menyja *Kalkulatori*, ose duke shtypur
sërish `Ctrl+F6` për të kaluar te tjetra. Ai e mban mend pamjen që përdorët së fundi.

- *E thjeshtë* është një kalkulator xhepi: shifra dhe katër veprimet.
- *Klasik* e shfaq vlerën në pesë forma njëherësh: dhjetore, heksadecimale, binare, oktale dhe në shënim shkencor.
- *Shkencor* shton funksione, një zgjedhje njësie këndi, një kujtesë dhe përgjigjen e fundit.
- *Programim* punon me numra të plotë të një madhësie të zgjedhur, në katër baza.

Te *E thjeshtë*, *Shkencor* dhe *Programim*, një pllakë tastesh nën rresht shkruan në të, si tastiera. Një tast
funksioni e mbështjell numrin para kursorit: `9` e pastaj `√` jep `SQRT(9)`.

## Shprehjet

| Çfarë shkruani | Çfarë është |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Numra |
| `$FF`, `0FFh`, `0x1F` | Numra heksadecimalë |
| `101b`, `0b101` | Numra binarë |
| `17o` | Një numër oktal |
| `+`, `-`, `*`, `/` | Katër veprimet |
| `^` | Fuqi: `2^10` |
| `%` | Mbetja e pjesëtimit të dy numrave të plotë |
| `&`, `\|`, `\`, `~` | Bitore: dhe, ose, ose ekskluziv, dhe jo |
| `<<`, `>>` | Zhvendosjet |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Krahasimet, që japin 1 ose 0 |
| `&&`, `\|\|` | Dhe, ose të dy të vërtetave |
| `(`, `)` | Kllapat |
| `PI` | Numri π |

Shkronjat e mëdha dhe të vogla janë njësoj. Shumëzimi dhe pjesëtimi vijnë para mbledhjes dhe zbritjes, dhe fuqia para
të gjithave.

Funksionet janë `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (katrori), `SQRT` (rrënja katrore), `LN`, `LG`
(logaritmi me bazë dhjetë), `EXP`, `SIGN`, dhe `IF(condition, a, b)`, që është `a` kur kushti është i vërtetë
dhe `b` në të kundërt.

## Klasik

![Pamja Klasik: shprehja 2*(3+4) dhe vlera e saj 14 në formë dhjetore, heksadecimale, binare, oktale dhe eksponenciale, me Kopjo si që zgjedh cila kopjohet](shots/calculator-classic.svg)

Pesë rreshtat e shfaqin vlerën në secilën formë; një numër që nuk është i plotë shfaq pjesën e plotë në
heksadecimal, binar dhe oktal.

- *Vlerëso* e llogarit shprehjen, si `Enter`.
- *Kopjo si* zgjedh formën, dhe *Kopjo* e vë vlerën në kujtesë në atë formë.
- *Mbyll* e mbyll kalkulatorin.

## Shkencor

![Pamja Shkencor: sqrt(2)*sin(45) e llogaritur në gradë si 1, me Gradë, Radianë dhe Gonë dhe pllakën e funksioneve](shots/calculator-scientific.svg)

- *Gradë*, *Radianë* dhe *Gonë* zgjedhin njësinë që marrin dhe japin funksionet trigonometrike.
- Më shumë funksione: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, dhe `!` pas një numri për faktorialin e tij. `E` është numri e.
- `ANS`, ose tasti *Ans*, është vlera e fundit e vlerësuar.
- Tastet e kujtesës: *MS* e ruan vlerën, *MR* e thërret, *M+* dhe *M−* i shtojnë dhe i heqin asaj, dhe *MC* e
  pastron.
- *2nd* dhe *hyp* ndryshojnë çfarë shkruajnë tastet e funksioneve: funksionet e anasjellta, dhe ato hiperbolike.

## Programim

![Pamja Programim: 255*3+1 e shfaqur si 2FE, 766, 1 376 dhe 10 1111 1110 në katër bazat, madhësia e fjalës, Me shenjë, dhe pllaka e shifrave heksadecimale dhe e veprimeve me bite](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* dhe *BIN* zgjedhin bazën në të cilën shkruani numrat. Vlera shfaqet në të katërt.
- *QWORD*, *DWORD*, *WORD* dhe *BYTE* zgjedhin madhësinë e numrit: 64, 32, 16 ose 8 bite. Një rezultat që nuk
  futet pritet në atë madhësi.
- *Me shenjë* e lexon numrin me shenjë. Kur nuk është i shënuar, ai nuk është kurrë negativ.
- Pjesëtimi jep një numër të plotë.
- Veprimet mund të shkruhen edhe si fjalë: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`,
  `SAR`, `ROL` dhe `ROR`.
- *Tastierë bitësh*, në menynë *Kalkulatori*, i shfaq 64 bitet në vend të tasteve. Një klik ose `Space` e
  përmbys një bit.

## Tastet

| Tasti | Çfarë bën |
|---|---|
| `Enter` | Vlerëson |
| `Ctrl+F6` | Pamja tjetër |
| `Ctrl+1` deri `Ctrl+4` | E thjeshtë, Klasik, Shkencor, Programim, kur terminali i dërgon këto taste |
| `Down` në rresht | Historiku i shprehjeve |
| `Esc` | Mbyll kalkulatorin |
