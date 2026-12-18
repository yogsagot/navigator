# Sudoku

Aizpiļdit režgi tai, kab kotrā rindā, kotrā kolonā i kotrā 3 × 3 blokā kotrs cipars nu 1 da 9 byutu tikai vīnreiz.
Izavielejit `≡ > Spēlis > Sudoku`. Kotra mīkla teik taiseita nu jauna, i jai ir tikai vīns atrisynuojums.

## Spēlēšona

| Tausteņs | Kū dora |
|---|---|
| Bultys | Puorvītoj kursoru (puori molai – apleik iz ūtru pusi) |
| `1`–`9` | Īraksta ciparu; tys pats cipars vēļreiz jū nūteira |
| `Del`, `Backspace`, `0` | Nūteira lauceņu |
| `Ins`, `P` | Īslēdz voi izslēdz zeimuļa režimu: tod cipari palīk par pīzeimem |
| `Alt+1`–`Alt+9` | Pīzeime kurā kotrā režimā |
| `F3` | Padūms |
| `F6` | Puorbaudeit |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Atsaukt / Atkuortuot |
| `F2` | Jauna mīkla |
| `F4` | Lobuokī laiki |
| `F5` | Īstateišona |
| `Esc` | Aiztaisa lūgu |

Klikšķs izavielej lauceņu. Mīklys dūtī cipari ir trekni, i jūs navar mainēt. Cipars, kas sasadur ar cytu taidu pošu
sovā rindā, kolonā voi blokā, ir ruodeits sorkonā kruosā, i ir īzeimāts kotrs lauceņš, kurā ir kursora lauceņa
cipars.

**Pīzeimis** ir mozi cipari lauceņā (radzami da trejim; rinda zam režgis uzskaita vysys kursora lauceņa pīzeimis).
Īrakstūt ciparu, tys teik izjimts nu apleik asūšūs lauceņu pīzeimem.

**Padūms** aizpylda vīnu lauceņu i pasaka, kam: tys ir vīneigais cipars, kas tymā dar, voi vīneiguo vīta, kas ciparam
palykuse jō rindā, kolonā voi blokā. **Puorbaudeit** īzeimej napareizi īrakstātūs lauceņus da jiusu nuokamajam
guojīnam.

## Atsagrīzšona pi mīklys

Ka aiztaisat lūgu voi izejat nu Navigator, cikom mīkla nav pabeigta, jei atsagrīž taida, kaidu jū atstuojat (ar
pīzeimem, laiku i vysu cytu), kod nuokamreiz attaisat Sudoku. `F2` tuos vītā suoc jaunu.

## Lobuokī laiki

Kotram leimiņam teik glabuoti desmit lobuokī laiki. Mīkla, kas atrisynuota ar padūmu, sarokstā natiek īraksteita.

## Īstateišona

| Leimiņs | Kas vajadzeigs jōs atrisynuošonai |
|---|---|
| Vīgls | Tikai lauceņi, kuros dar vīns vīneigs cipars; dūti vysmoz 36 cipari |
| Vydejs | Ari cipari, kurim rindā, kolonā voi blokā palykuse vīna vīta |
| Gryuts | Vairuok par tū: puori, kēdis voi cipara izmieginuošona |

OK izveidoj jaunu mīklu. Tys teik glabuots `navigator.ini` kai `difficulty` sadaļā `[plugin_sudoku]`.
