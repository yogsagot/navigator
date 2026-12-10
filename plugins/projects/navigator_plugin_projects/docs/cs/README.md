# Projekty

![Projekt: strom jeho složky vlevo, dva soubory v kartách a text druhého z nich](shots/project.svg)

*Soubor > Projekty > Otevřít* vybere složku ze [stromu](../trees.md#změna-adresáře) a otevře ji jako projekt: okno
editoru se soubory složky ve stromu vlevo a s kartou pro každý otevřený soubor nad textem. Složka může být na disku
nebo kdekoli, kam dosáhne panel, například na serveru SFTP, v archivu nebo v kontejneru; soubor z jiné jednotky se
načte a při uložení vrátí zpět, jak to tam dělá `F4`.

| Klávesa nebo myš | Co dělá |
|---|---|
| `Enter` nebo poklepání na soubor ve stromu | Otevře jej v kartě, nebo přenese jeho kartu dopředu |
| `Enter` na adresáři, `+`, `-` | Rozbalí nebo sbalí větev |
| `Alt+F1` | Přechází mezi stromem a textem |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Další karta, předchozí karta |
| Kliknutí na kartu | Zobrazí její soubor |
| Kliknutí na `×` karty | Zavře ji; byl-li text změněn, nejprve se zeptá |
| Tažení karty | Přesune ji po liště |
| Kliknutí pravým tlačítkem na kartu | *Zavřít*, *Zavřít vše*, *Zavřít ostatní* |
| Tažení čáry mezi stromem a textem | Rozšíří nebo zúží strom; poklepání jej vrátí zpět |
| `Ctrl+R`, `Ctrl+H` ve stromu | Znovu načte strom; zobrazí nebo skryje soubory začínající tečkou |

Každá karta si uchovává vlastní kurzor, blok, značky a historii kroků zpět a `F2`, hledání a nabídka *Editor*
pracují se zobrazenou kartou. `Ctrl+F2` uloží všechny změněné karty. Zavření okna se postupně zeptá na každý změněný
soubor.

*Soubor > Projekty > Seznam* vypíše dříve otevřené projekty, nejnovější první, stejně jako seznam dříve upravovaných
souborů (`Space` jeden připne, `Delete` jej zapomene). Projekt se znovu otevře tak, jak jste jej opustili: jeho
karty, zobrazená karta, místo v každém souboru, šířka stromu a jeho otevřené větve. Posledních pět otevřených projektů
je také uvedeno na konci samotné nabídky *Projekty*, očíslovaných `1` až `5`.
