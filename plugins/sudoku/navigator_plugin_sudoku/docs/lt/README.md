# Sudoku

Užpildykite tinklelį taip, kad kiekvienoje eilutėje, kiekviename stulpelyje ir kiekviename 3 × 3 bloke kiekvienas
skaitmuo nuo 1 iki 9 būtų po vieną kartą. Pasirinkite `≡ > Žaidimai > Sudoku`. Kiekvienas galvosūkis sukuriamas iš
naujo ir turi lygiai vieną sprendinį.

## Žaidimas

| Klavišas | Ką daro |
|---|---|
| Rodyklės | Perkelia žymeklį (už krašto – apsukus į kitą pusę) |
| `1`–`9` | Įrašo skaitmenį; tas pats skaitmuo dar kartą jį išvalo |
| `Del`, `Backspace`, `0` | Išvalo langelį |
| `Ins`, `P` | Įjungia arba išjungia pieštuko režimą: tada skaitmenys tampa pastabomis |
| `Alt+1`–`Alt+9` | Pastaba bet kuriuo režimu |
| `F3` | Užuomina |
| `F6` | Tikrinti |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Anuliuoti / Grąžinti |
| `F2` | Naujas galvosūkis |
| `F4` | Geriausi laikai |
| `F5` | Nustatymai |
| `Esc` | Uždaro langą |

Spustelėjimas parenka langelį. Pačio galvosūkio skaitmenys yra paryškinti ir jų pakeisti negalima. Skaitmuo, kuris
kertasi su kitu tokiu pat savo eilutėje, stulpelyje ar bloke, rodomas raudonai, ir pažymimas kiekvienas langelis,
kuriame yra žymeklio langelio skaitmuo.

**Pastabos** yra maži skaitmenys langelyje (rodomos iki trijų; eilutė po tinkleliu išvardija visas žymeklio langelio
pastabas). Įrašytas skaitmuo pašalinamas iš aplinkinių langelių pastabų.

**Užuomina** užpildo vieną langelį ir pasako kodėl: tai vienintelis jam tinkantis skaitmuo arba vienintelė skaitmeniui
likusi vieta jo eilutėje, stulpelyje ar bloke. **Tikrinti** pažymi neteisingai įrašytus langelius iki kito jūsų
ėjimo.

## Grįžimas prie galvosūkio

Jei uždarote langą arba išeinate iš Navigator neišsprendę galvosūkio, kitą kartą atidarius Sudoku jis grįžta toks,
kokį palikote (su pastabomis, laiku ir viskuo kitu). `F2` vietoj to pradeda naują.

## Geriausi laikai

Kiekvienam sudėtingumui saugoma dešimt geriausių laikų. Galvosūkis, išspręstas su užuomina, į sąrašą neįtraukiamas.

## Nustatymai

| Sudėtingumas | Ko reikia jam išspręsti |
|---|---|
| Lengvas | Tik langelių, kuriuose tinka vienas vienintelis skaitmuo; duota bent 36 skaitmenys |
| Vidutinis | Taip pat skaitmenų, kuriems eilutėje, stulpelyje ar bloke liko viena vieta |
| Sunkus | Daugiau nei to: porų, grandinių ar skaitmens bandymo |

OK sukuria naują galvosūkį. Tai saugoma `navigator.ini` kaip `difficulty` skyriuje `[plugin_sudoku]`.
