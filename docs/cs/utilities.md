# Nástroje

## Seznam procesů

*Nástroje > Seznam procesů* zobrazí běžící procesy.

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

## Služby

*Nástroje > Služby* vypíše služby systému a ovládá je, prostřednictvím systemd, OpenRC, runit nebo SysVinit.

![Okno Služby: sedm jednotek s jejich stavem a tím, zda se spouštějí při startu systému](shots/services.svg)

| Klávesa | Co dělá |
|---|---|
| `Enter` | Zobrazí podrobnosti služby |
| `F3` | Zobrazí její protokol a sleduje jej |
| `F4` | Upraví její konfiguraci |
| `F5`, `F6`, `F7` | Spustí, restartuje, znovu načte |
| `F8`, `Del` | Zastaví, po dotazu |
| `Ctrl+E`, `Ctrl+D` | Povolí a zakáže spouštění při startu systému |
| `Ctrl+U` | Zobrazí vaše vlastní služby |
| `Ctrl+A` | Zobrazí jednotky všech typů |
| `Ctrl+S` | Filtruje seznam |
| `Ctrl+R` | Znovu načte seznam |

Změna systémové služby obvykle vyžaduje roota, což se vám nabídne.

## Monitor systému

*Nástroje > Monitor systému* zobrazí zatížení každého procesoru, použitou paměť a odkládací prostor (swap) a teploty
a otáčky ventilátorů, které počítač hlásí.

![Okno Monitor systému: pruh pro každý procesor, paměť a swap a dvě teploty](shots/system-monitor.svg)

## Úprava prostředí

*Nástroje > Upravit prostředí* zobrazí proměnné prostředí, které dostávají programy spuštěné z Navigatoru, a umožní
je změnit.

![Editor proměnných prostředí: proměnné v seznamu a hodnota té pod kurzorem](shots/environment.svg)

- *Proměnné* vypisuje názvy. Hodnota proměnné pod kurzorem je na řádku *Hodnota*, kde ji můžete upravit.
- *Přejmenuj* dá proměnné jiný název.
- *Připojit* přidá novou proměnnou.
- *Odstranit* odebere proměnnou pod kurzorem.
- *OK* změny ponechá; *Storno* je všechny zahodí.

Změny se projeví v programech, které Navigator od té chvíle spustí: v externím prohlížeči a editoru, v příkazech
uživatelské nabídky a v shellu v konzoli. Platí, dokud Navigator neopustíte.

## Informace o systému

*Nástroje > Informace o systému* ukáže, co je počítač zač: *Základní deska* a procesor, *Disky*, *Paměť* a pod
*Ostatní* systém, jeho jádro, název hostitele a jak dlouho běží.

![Dialogové okno Informace o systému: základní deska, disky, paměť a systém](shots/system-information.svg)

## Kalendář

*Nástroje > Kalendář* zobrazí měsíc s vyznačeným dnešním dnem. Pod týdny je den pod kurzorem vypsán ve formátu
data z nastavení [Země](settings.md#země).

![Okno Kalendář zobrazující leden 2026](shots/calendar.svg)

| Klávesa | Co dělá |
|---|---|
| Šipky | Přecházejí ze dne na den |
| `PgUp`, `PgDn` | Předchozí a další měsíc |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Předchozí a další rok |
| `M`, `Y` | Zvolí měsíc nebo rok ze seznamu |
| `T` | Přejde na dnešek; totéž dělá tlačítko *Dnešní datum* |
| `C` | Přepíná mezi druhým kalendářem a gregoriánským |
| `Esc` | Zavře kalendář |

Nabídka *Kalendář* obsahuje tytéž příkazy a dva další. *Typ kalendáře* zobrazí měsíc v jiném kalendáři, například
v hebrejském, islámském nebo perském. *Zobraz. kalendáře* určuje, co z něj se zobrazí vedle gregoriánského měsíce:
jen jeho měsíc, den v něm vypsaný pod gregoriánským měsícem, jeho měsíc s gregoriánským dnem vypsaným pod ním,
nebo oba měsíce vedle sebe.

## Tabulka znaků

`Ctrl+B` nebo *Nástroje > Tabulka znaků* najde znak a napíše jej tam, kde je kurzor.

![Dialogové okno Tabulka znaků: bloky vlevo, znaky bloku Basic Latin a název a kódy zvoleného znaku](shots/character-table.svg)

- *Hledat* najde znaky podle názvu, například `arrow` nebo `euro`.
- Seznam vlevo volí skupinu znaků a řádek pod ním zužuje skupiny podle názvu.
- Mřížka vpravo zobrazuje skupinu. Znak pod kurzorem je popsán dole.
- *Vložit* napíše znak a *Kopírovat* jej umístí do schránky.

Na terminálu nastaveném na prosté znaky ASCII je tabulkou *Tabulka ASCII* z DOS Navigatoru: 256 znaků s kódem
znaku pod kurzorem v desítkové a šestnáctkové soustavě.

## SmartPad

`Alt+Q` nebo položka *SmartPad* v nabídce `≡` otevře poznámkový blok, který se uchovává z jednoho sezení do
dalšího. Při každém otevření přidá na konec řádek s datem a časem a umístí kurzor pod něj, takže se blok čte jako
deník. Je to okno [editoru](editor.md) a při zavření se samo uloží.

## Systémová nabídka

Nabídka `≡` na levém konci lišty nabídek obsahuje to, co patří k Navigatoru jako celku.

| Položka | Co dělá |
|---|---|
| *O programu* | Zobrazí verzi, licenci a autora |
| *Paleta příkazů* | Najde jakýkoli [příkaz](windows.md#paleta-příkazů) podle několika jeho písmen |
| *Překreslit obrazovku* | Znovu vykreslí celou obrazovku přes to, co na ní zanechal jiný program |
| *Spořič obrazovky* | Hned spustí spořič obrazovky |
| *Výřez z obrazovky*, `Shift+Alt+Ins` | Zkopíruje obdélník obrazovky do schránky |
| *Uživatelská obrazovka*, `Alt+F5` | Zobrazí [konzoli](console.md#konzole), dokud nestisknete klávesu |
| *Okno výstupu*, `Ctrl+O` | Odsune okna, abyste mohli psát v konzoli, a vrátí je zpět |
| *SmartPad*, `Alt+Q` | Otevře [poznámkový blok](#smartpad) |
| *Koš zap/vyp* | Zobrazí nebo skryje koš, na který se soubory přetahují, aby se smazaly |
| *Hry > Tetris a Pentix*, `Alt+F9` | Otevře [hru](game.md) |

`Alt+X` Navigator opustí. Nejprve se zeptá; *Příště se neptat* v otázce nebo *Ukončení programu* na stránce
[Potvrzení](settings.md#potvrzení) dotaz vypne.
