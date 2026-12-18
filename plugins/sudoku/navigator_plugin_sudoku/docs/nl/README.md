# Sudoku

Vul het diagram zo in dat elke rij, elke kolom en elk blok van 3 × 3 de cijfers 1 tot en met 9 elk één keer bevat. Kies `≡ > Spellen > Sudoku`. Elke puzzel wordt vers gemaakt en heeft precies één oplossing.

## Spelen

| Toets | Wat hij doet |
|---|---|
| Pijltoetsen | Verplaatsen de cursor (voorbij een rand, rond naar de andere kant) |
| `1`–`9` | Vult het cijfer in; hetzelfde cijfer nog eens wist het |
| `Del`, `Backspace`, `0` | Wist het vakje |
| `Ins`, `P` | Potloodmodus aan of uit: cijfers worden dan notities |
| `Alt+1`–`Alt+9` | Een notitie, in beide modi |
| `F3` | Hint |
| `F6` | Controleren |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Ongedaan maken / Herhalen |
| `F2` | Nieuwe puzzel |
| `F4` | Beste tijden |
| `F5` | Instellen |
| `Esc` | Sluit het venster |

Een klik kiest een vakje. De eigen cijfers van de puzzel zijn vet en kunnen niet worden gewijzigd. Een cijfer dat botst met een ander in zijn rij, kolom of blok, wordt rood getoond, en elk vakje met het cijfer onder de cursor wordt gemarkeerd.

**Notities**: kleine cijfers in een vakje (er worden er tot drie getoond; de regel onder het diagram somt ze alle op voor het vakje onder de cursor). Een cijfer invullen haalt het uit de notities eromheen.

**Hint** vult één vakje in en zegt waarom: het enige cijfer dat erin past, of de enige plek die voor een cijfer overblijft in zijn rij, kolom of blok. **Controleren** markeert de verkeerd ingevulde vakjes, tot uw volgende zet.

## Terugkomen bij een puzzel

Sluit u het venster, of verlaat u Navigator, met een onafgemaakte puzzel, dan komt die terug zoals u hem achterliet (notities, tijd en al) wanneer u Sudoku de volgende keer opent. `F2` begint in plaats daarvan een nieuwe.

## Beste tijden

Per moeilijkheid worden de tien beste tijden bewaard. Een puzzel die met een hint is opgelost, telt niet mee.

## Instellen

| Moeilijkheid | Wat het oplossen vraagt |
|---|---|
| Makkelijk | Alleen vakjes waar maar één cijfer past; minstens 36 gegeven cijfers |
| Gemiddeld | Ook cijfers met nog maar één plek over in een rij, kolom of blok |
| Moeilijk | Meer dan dat: paren, ketens of een cijfer uitproberen |

OK maakt een nieuwe puzzel. Hij wordt in `navigator.ini` bewaard als `difficulty` onder `[plugin_sudoku]`.
