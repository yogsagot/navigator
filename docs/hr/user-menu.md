# Korisnički izbornik i pridruživanja datoteka

## Korisnički izbornik

`F2` otvara izbornik vaših vlastitih naredbi. Navigator traži datoteku naziva `.navigator-menu.ini` u mapi ploče i u
svakoj mapi iznad nje; to je *lokalni* izbornik. Ako je nema, koristi *globalni*, `menu.ini` u Navigatorovoj
konfiguracijskoj mapi.

![Korisnički izbornik koji dolazi s Navigatorom: četiri naredbe i pet podizbornika](shots/user-menu.svg)

U izborniku `F2` prebacuje između lokalnog i globalnog izbornika, a `F4` otvara prikazani u uređivaču.
*Mogućnosti > Globalna definicija izbornika* i *Lokalna definicija izbornika* također ih uređuju.

### Pisanje izbornika

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` je stavka. Uvučeni retci ispod nje su dodatne naredbe iste stavke.
- `[Name]` započinje podizbornik, a `[Name/Inner]` podizbornik unutar njega.
- Redak samo s `-` je razdjelnik.
- `~` ispred slova čini ga prečacem stavke. Naslov koji počinje s `F1` do `F12` i razmakom bira se tom tipkom.

Ovo označava datoteku pod pokazivačem u aktivnoj ploči:

| Pišete | Postaje |
|---|---|
| `!` | Naziv bez nastavka |
| `.!` | Nastavak, s točkom |
| `!.!` | Cijeli naziv |
| `!\` | Mapa, koja završava s `/` |
| `!/` | Mapa, bez završnog `/` |
| `!!` | Znak `!` |

Isto sa `$` umjesto `!` označava datoteku u drugoj ploči, pa za vlastiti `$` napišite `$$`. `%1` je datoteka koja
navodi označene nazive aktivne ploče, a `%2` one druge ploče.

`%3` do `%9` su riječi koje se traže kad se stavka izvodi. Redak `<Title` daje pitanju naslov, a `<=text` upisuje
odgovor od kojeg se polazi.

Nazivi se po potrebi navode za ljusku, zato ih ne stavljajte u navodnike. Naredbe se izvode u ljusci konzole, kao
da ste ih sami upisali.

## Pridruživanja datoteka

Još pet datoteka u konfiguracijskoj mapi određuje kako se postupa sa svakom vrstom datoteke. Svaka ima odjeljak za
svaku masku datoteka.

| Datoteka | Što određuje | Uređuje se iz |
|---|---|---|
| `extensions.ini` | Što `Enter` pokreće za datoteku | *Mogućnosti > Uredi datoteku nastavaka* |
| `viewers.ini` | Što `F3` pokreće umjesto preglednika | *Mogućnosti > Preglednici* |
| `editors.ini` | Što `F4` pokreće umjesto uređivača | *Mogućnosti > Uređivači* |
| `quickrun.ini` | Što pokreću `Ctrl+Shift+F1` do `Ctrl+Shift+F10` | *Mogućnosti > Uredi datoteku Quick run* |
| `highlight.ini` | Kako uređivač i preglednik boje datoteku, te mogućnosti uređivača za nju | *Mogućnosti > Uredi datoteku isticanja* |

`Alt+F3` uvijek koristi Navigatorov vlastiti preglednik. `Alt+F4` koristi program iz `editors.ini` dok `F4` koristi
Navigatorov uređivač, i obrnuto; vidi [uređivač](editor.md#otvaranje-datoteke). Svaka se datoteka zapisuje s primjerima
pri prvom pokretanju Navigatora. `highlight.ini` opisan je pod [Isticanje
sintakse](editor.md#isticanje-sintakse).
