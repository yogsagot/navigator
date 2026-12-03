# Dialogová okna

Dialogové okno drží klávesnici, dokud jej nezavřete.

## Klávesy v dialogovém okně

| Klávesa | Co dělá |
|---|---|
| `Tab`, `Shift+Tab` | Přejde na další nebo předchozí ovládací prvek |
| `Alt` a zvýrazněné písmeno | Přejde na ovládací prvek s tímto písmenem |
| `Enter` | Stiskne výchozí tlačítko, označené šipkami |
| `Esc` | Zavře dialogové okno, aniž by cokoli udělalo |
| `Space` | Zaškrtne pole nebo vybere přepínač |
| `Down` na řádku, vedle kterého je `↓` | Otevře historii řádku |
| `F1` | Zobrazí nápovědu k tomuto dialogovému oknu |

V seznamu historie `Enter` převezme položku a `Del` ji zapomene.

## Výběr souboru

Několik příkazů žádá soubor stejným dialogovým oknem: nahoře řádek s názvem a pod ním soubory a adresáře
prohlíženého místa.

![Dialogové okno Otevřít soubor: řádek pro název, vlevo adresáře a vpravo soubory](shots/file-dialog.svg)

- *Název* je název souboru. Můžete napsat celou cestu. Název s `*` nebo `?`, nebo název adresáře, vypíše tyto
  soubory, místo aby jeden vybral.
- *Soubory* vypisuje odpovídající soubory. Psaní písmen tam najde název, který jimi začíná.
- *Adresáře* vypisuje adresáře; `Enter` na jednom z nich do něj vstoupí.
- Podokno dole zobrazuje cestu a velikost a datum souboru pod kurzorem.
- *OK*, nebo `Enter` na souboru, soubor vybere.

`Left` a `Right` přecházejí mezi seznamy a tlačítky.
