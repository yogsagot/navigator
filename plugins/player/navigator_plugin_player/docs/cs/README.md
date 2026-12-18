# Přehrávač

Zásuvný modul player přehrává hudbu na pozadí, zatímco pracujete: vyberte v panelu skladby nebo celé adresáře a přehrajte je; malé okno ukazuje frontu. Používá [mpv](https://mpv.io), který musí být nainstalován (balíček `mpv`); bez něj jsou příkazy zašedlé a říkají to.

## Přehrávání

`Nástroje > Zásuvné moduly > Fronta přehrávání` nebo místní nabídka (pravé tlačítko myši, pod *Zásuvné moduly*) zvukového souboru či adresáře:

| Příkaz | Co dělá |
|---|---|
| *Přehrát vybrané* | Hned přehraje vybrané soubory (nebo ten pod kurzorem) místo toho, co bylo ve frontě |
| *Přidat do fronty* | Přidá je za to, co je ve frontě; přehraje je, pokud nic nehraje |
| *Zobrazit přehrávač* | Otevře okno fronty |
| *Zastavit* | Zastaví přehrávání a vyprázdní frontu |

Adresář se přehraje celý, se vším, co obsahuje. Seznamy skladeb (`.m3u`, `.pls`, `.cue`) se přehrají jako seznam, kterým jsou.

## Okno přehrávače

Okno ukazuje, co hraje, jak daleko přehrávání je, hlasitost a frontu (`▶` označuje hrající skladbu). Jeho zavřením hudba nepřestane hrát; *Zobrazit přehrávač* je znovu otevře. Jeho klávesy:

| Klávesa | Co dělá |
|---|---|
| `Space` | Pozastavit, nebo znovu přehrát |
| `Enter` | Přehrát skladbu pod kurzorem |
| `Ctrl+Right` / `Ctrl+Left` | Další / předchozí skladba |
| `Right` / `Left` | Přetočit vpřed / zpět (5 sekund) |
| `Gray +` / `Gray -` | Zesílit / zeslabit hlasitost |
| `Ins` | Přidat výběr panelu do fronty |
| `Del` | Odebrat skladbu pod kurzorem z fronty |

Tytéž příkazy jsou v nabídce *Přehrávač* okna a lze je přemapovat ve `Volby > Konfigurace > Klávesové zkratky`.

## Když se Navigator ukončí

Hudba se zastaví. Je-li `stop_on_exit` vypnuto, hraje dál a příští Navigator převezme tutéž frontu.

## Nastavení

V `navigator.ini`, v sekci `[plugin_player]`:

| Nastavení | Co dělá |
|---|---|
| `enter_plays` | `Enter` na zvukovém souboru jej přehraje místo toho, co říká `extensions.ini` (zpočátku vypnuto) |
| `stop_on_exit` | Hudba se zastaví, když se Navigator ukončí (zpočátku zapnuto) |
| `mpv_options` | S čím se mpv spouští (zpočátku `--no-video`: jen zvuk) |
| `seek_seconds` | O kolik přetáčejí `Left` a `Right` (5) |
