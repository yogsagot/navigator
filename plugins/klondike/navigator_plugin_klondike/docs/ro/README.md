# Solitaire Klondike

Jocul de pasiență pentru un singur jucător. Alegeți `≡ > Jocuri > Solitaire Klondike`.

## Regulile

Pachetul se împarte în șapte coloane, ultima carte din fiecare fiind cu fața în sus; restul este talonul, în stânga sus. Mutați toate cele 52 de cărți pe cele patru fundații din dreapta sus: fiecare începe cu un As și se construiește crescător într-o singură culoare până la Rege.

- În coloane, o carte se pune pe una cu un rang mai mare, de cealaltă culoare (un 7 roșu pe un 8 negru). Un șir construit astfel se mută împreună.
- O coloană goală primește doar un Rege (cu tot ce este construit pe el).
- Când cărțile cu fața în sus ale unei coloane sunt mutate, cartea de sub ele se întoarce cu fața în sus.
- Talonul împarte pe decartul de lângă el, câte o carte sau câte trei (vedeți Configurare); doar cartea de deasupra decartului poate fi jucată. Când talonul se golește, ia înapoi decartul și împarte din nou.

## Jocul

Cu mouse-ul: faceți clic pe o carte ca s-o ridicați, împreună cu cărțile de pe ea; faceți clic pe un teanc ca să le puneți acolo. Un clic pe talon trage. Un dublu clic trimite o carte pe fundația ei.

| Tastă | Ce face |
|---|---|
| `Left`, `Right` | Mută cursorul de la un teanc la altul |
| `1`–`7` | Merge la coloana respectivă |
| `Up`, `Down` | Într-o coloană, cartea de ridicat (și odată cu ea cele de sub ea) |
| `Enter` | Ridică sau pune jos pe teancul cursorului |
| `Esc` | Pune înapoi ce ați ridicat (dacă nu ați ridicat nimic: închide fereastra) |
| `Space` | Trage din talon |
| `F`, `Ins` | Trimite cartea cursorului pe fundația ei |
| `Ctrl+Z`, `Alt+Backspace` | Anulare |
| `F3` | Terminare automată: odată ce toate cărțile sunt cu fața în sus, tot ce a rămas urcă singur |
| `F2` | Împărțire nouă |
| `F4` | Rezultate |
| `F5` | Configurare |

Ce ați ridicat este afișat cu galben. Cărțile cu fața în jos ale unei coloane sunt strânse într-o singură carte cu numărul lor pe ea. Mutările și timpul sunt afișate deasupra mesei; ceasul pornește la prima dumneavoastră mutare și se oprește cât timp sunteți în altă fereastră.

## Rezultate

Pentru fiecare mod de tragere: împărțirile jucate și câștigate, cel mai rapid câștig și câștigul cu cele mai puține mutări. O împărțire contează ca jucată de îndată ce ați făcut o mutare în ea.

## Configurare

*Tragere*: *Câte o carte* sau *Câte trei cărți (mai greu)*. OK împarte din nou. Este păstrată în `navigator.ini` ca `draw` sub `[plugin_klondike]`.
