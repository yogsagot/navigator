# Hudba

Zásuvný modul music čte tagy vašich skladeb – MP3, FLAC, Ogg, Opus, M4A a dalších –, ukazuje je v panelech, podle nich přejmenovává skladby a upravuje je.

## V panelech

Okno *Nastavení sloupců* (`Alt+K`) nabízí pro podrobné zobrazení *Umělec*, *Album*, *Název*, *Skladba* (`3/12`) a *Délka* (`3:45`), zpočátku všechny vypnuté. `Alt+B` (pořadí řazení) nabízí *podle alba a skladby*: podle umělce alba, alba, disku a skladby, tak jak album hraje.

Skladby se čtou jen tehdy, je-li zobrazen některý z těchto sloupců nebo je panel seřazen podle alba, takže adresář, kde je nepoužíváte, nic nestojí.

## Přejmenovat podle tagů

Označte skladby a zvolte `Nástroje > Zásuvné moduly > Hudební tagy > Přejmenovat podle tagů...` (také v `Soubor > Nástroje přejmenování`). Otevře se okno hromadného přejmenování (`Alt+A`) s tagy každé skladby jako poli masky názvu, počínaje `[F:track] - [F:title]`: z `track01.mp3` se stane `01 - Hells Bells.mp3`. Masku upravte podle libosti:

| Pole | Co vloží |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Umělce, umělce alba |
| `[F:album]`, `[F:title]`, `[F:genre]` | Album, název skladby, její žánr |
| `[F:track]`, `[F:disc]` | Číslo skladby, na dvě číslice (`03`); číslo disku |
| `[F:year]` | Rok |

Znak `/` v tagu (`AC/DC`) se změní na `_` a skladba bez tagu nechá to pole prázdné. Vše, co okno umí, je k dispozici: náhled každého nového názvu, kontroly i `Ctrl+Z`.

## Upravit tagy

`Nástroje > Zásuvné moduly > Hudební tagy > Upravit tagy...` nebo *Hudba: upravit tagy...* v místní nabídce skladby (pravé tlačítko myši, pod *Zásuvné moduly*) ukáže název, umělce, album, umělce alba, rok, skladbu, disk a žánr. Je-li označeno více skladeb, pole ukazuje, co mají všechny, a je prázdné, kde se liší: zapíší se jen pole, která změníte, a to do každé označené skladby. Vyprázdnění pole, které měly všechny, ten tag odstraní.

Skladby se zapisují ve vlákně, u mnoha s oknem průběhu. `Soubor > Zpět` (`Ctrl+Z`) vrátí staré tagy.

Zásuvný modul potřebuje balíček Pythonu `mutagen`; bez něj jsou příkazy zašedlé a říkají to.
