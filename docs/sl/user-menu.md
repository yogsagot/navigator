# Uporabniški meni in povezave datotek

## Uporabniški meni

`F2` odpre meni vaših lastnih ukazov. Navigator išče datoteko z imenom `.navigator-menu.ini` v mapi plošče in v
vsaki mapi nad njo; to je *lokalni* meni. Če je ni, uporabi *globalnega*, `menu.ini` v Navigatorjevi konfiguracijski
mapi.

![Uporabniški meni, ki ga dobi Navigator: štirje ukazi in pet podmenijev](shots/user-menu.svg)

V meniju `F2` preklaplja med lokalnim in globalnim menijem, `F4` pa odpre prikazanega v urejevalniku.
Uredita ju tudi *Možnosti > Globalna definicija menija* in *Lokalna definicija menija*.

### Pisanje menija

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` je ukaz. Zamaknjene vrstice pod njim so dodatni ukazi istega ukaza.
- `[Name]` začne podmeni, `[Name/Inner]` pa podmeni znotraj njega.
- Vrstica samo z `-` je ločilo.
- `~` pred črko jo naredi za bližnjico ukaza. Napis, ki se začne s `F1` do `F12` in presledkom, se izbere s to
  tipko.

Ti znaki pomenijo datoteko pod kazalcem v aktivni plošči:

| Zapišete | Postane |
|---|---|
| `!` | Ime brez končnice |
| `.!` | Končnica s piko |
| `!.!` | Celotno ime |
| `!\` | Mapa, ki se konča z `/` |
| `!/` | Mapa brez končnega `/` |
| `!!` | Znak `!` |

Enako z `$` namesto `!` pomeni datoteko v drugi plošči, zato za svoj `$` zapišite `$$`. `%1` je datoteka, ki
našteva označena imena aktivne plošče, `%2` pa imena druge plošče.

`%3` do `%9` so besede, po katerih vas vpraša, ko se ukaz izvaja. Vrstica `<Title` da vprašanju naslov, `<=text`
pa izpolni odgovor, od katerega začnete.

Imena so po potrebi za lupino zapisana v narekovajih, zato jih ne dajajte v narekovaje sami. Ukazi tečejo v lupini
konzole, kot da bi jih vtipkali.

## Povezave datotek

Še pet datotek v konfiguracijski mapi določa, kako se obravnava posamezna vrsta datotek. Vsaka ima razdelek za
vsako masko datotek.

| Datoteka | O čem odloča | Urejanje iz |
|---|---|---|
| `extensions.ini` | Kaj za datoteko zažene `Enter` | *Možnosti > Uredi datoteko končnic* |
| `viewers.ini` | Kaj namesto pregledovalnika zažene `F3` | *Možnosti > Pregledovalniki* |
| `editors.ini` | Kaj namesto urejevalnika zažene `F4` | *Možnosti > Urejevalniki* |
| `quickrun.ini` | Kaj zaženejo `Ctrl+Shift+F1` do `Ctrl+Shift+F10` | *Možnosti > Uredi datoteko Quick run* |
| `highlight.ini` | Kako urejevalnik in pregledovalnik obarvata datoteko ter urejevalnikove možnosti zanjo | *Možnosti > Uredi datoteko poudarjanja* |

`Alt+F3` vedno uporabi Navigatorjev pregledovalnik. `Alt+F4` uporabi program iz `editors.ini`, medtem ko `F4`
uporabi Navigatorjev urejevalnik, in obratno; glejte [urejevalnik](editor.md#odpiranje-datoteke). Vsaka datoteka se
ob prvem zagonu Navigatorja zapiše s primeri. `highlight.ini` je opisan v razdelku [Barvanje
skladnje](editor.md#barvanje-sintakse).
