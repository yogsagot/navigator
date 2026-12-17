# Seznam procesů

*Nástroje > Zásuvné moduly > Seznam procesů* zobrazí běžící procesy.

![Okno Seznam procesů: osm procesů s jejich uživatelem, stavem, podílem CPU, pamětí a příkazem](shots/process-list.svg)

| Klávesa | Co dělá |
|---|---|
| Psaní, `F4` | Omezí seznam na procesy, jejichž příkaz, název, uživatel nebo číslo obsahuje text; `Esc` filtr vymaže |
| `Ctrl+T` | Zobrazí procesy jako strom rodičů a potomků |
| `Ctrl+H` | Zobrazí jen vaše vlastní procesy |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Seřadí podle čísla, uživatele, stavu, zatížení CPU, paměti, příkazu |
| `Left`, `Right` | Posouvá dlouhé příkazy |
| `F3` | Zobrazí podrobnosti procesu |
| `F7` | Pošle zvolený signál |
| `F8`, `Del` | Ukončí proces, po dotazu |
| `Ctrl+R` | Znovu načte seznam |

Kliknutí na titulek sloupce podle něj seřadí. Když je signál odmítnut pro nedostatek oprávnění, nabídne se vám
odeslat jej jako root.

## Monitor systému

*Nástroje > Zásuvné moduly > Monitor systému* zobrazí zatížení každého procesoru, použitou paměť a odkládací prostor (swap) a teploty
a otáčky ventilátorů, které počítač hlásí.

![Okno Monitor systému: pruh pro každý procesor, paměť a swap a dvě teploty](shots/system-monitor.svg)
