# Git

Zásuvný modul git přináší git do Navigatoru: stav každého souboru a větev v panelech a gitové nástroje PyCharmu --
historii repozitáře s jeho větvemi, okno pro přípravu a commit změn a okno větví. Pracuje s repozitářem, ve kterém je
aktivní panel, a sám spouští příkaz `git`, takže potřebuje jen nainstalovaný git a nic jiného.

| Příkaz | Klávesa | Co otevře |
|---|---|---|
| `Nástroje > Zásuvné moduly > Git > Historie` | `Ctrl+Shift+G` | [Historie](#historie) |
| `Nástroje > Zásuvné moduly > Git > Commit...` | `Alt+Shift+G` | [Okno Commit](#okno-commit) |
| `Nástroje > Zásuvné moduly > Git > Větve...` | `Ctrl+Shift+B` | [Větve](#větve) |

Klávesa, kterou už používá jiný zásuvný modul nebo vaše vlastní klávesové zkratky, zůstane volná;
`Volby > Konfigurace > Klávesové zkratky` uvádí klávesy oken pod *Historie Git* a *Git commit*. Mimo repozitář jsou
příkazy zašedlé a nabídka říká proč. Místní nabídka souboru v panelu (pravé tlačítko myši, pod *Zásuvné moduly*) má
*Git: historie tohoto souboru*, která otevře Historii jen pro tento soubor.

## Historie

Vlevo jsou větve: *Všechny větve*, ta, na které jste přepnuti (*HEAD*), místní větve, vzdálené větve podle vzdáleného
repozitáře a tagy. `Enter` na některé z nich zobrazí její historii.

Vpravo jsou commity, nejnovější nahoře, každý s grafem commitů, větvemi a tagy, které na něj ukazují, předmětem,
autorem, datem a krátkým hashem. Psaní jde do řádku *Filtr* nad nimi, který ponechá jen commity, jejichž předmět,
autor nebo hash obsahuje každé napsané slovo. Historie načte tolik commitů, kolik určuje `Volby > Nastavení > Git`
(zpočátku 1000).

Pod commity je ten pod kurzorem (jeho hash, autor, datum a celá zpráva) a soubory, které změnil. `Enter` nebo `F3` na
souboru jej zobrazí vedle jeho verze před commitem.

| Klávesa | Co dělá |
|---|---|
| `Tab`, `Shift+Tab` | Přesun mezi větvemi, commity a soubory |
| `Enter` | Na větvi zobrazí její historii; na commitu přejde na jeho soubory; na souboru zobrazí jeho změny |
| `F3` | Soubor pod kurzorem vedle jeho verze před commitem |
| `Ctrl+A` | Historie všech větví |
| `Ctrl+R` | Znovu načíst repozitář |
| `Esc` | Zavřít okno |

## Okno Commit

Změny v pracovním stromu, ve skupinách *Konflikty*, *Připravené*, *Změny* a *Nesledované*, každý soubor s písmenem,
které mu dávají panely: `M` změněný, `A` přidaný, `D` smazaný, `R` přejmenovaný, `?` nesledovaný, `U` v konfliktu.
Soubor změněný jak v tom, co je připraveno, tak i potom, je uveden dvakrát.

| Klávesa | Co dělá |
|---|---|
| `Space`, `Ins` | Připraví soubor pod kurzorem, nebo jej z přípravy vyjme, je-li připraven; na záhlaví skupiny celou skupinu. Příprava souboru v konfliktu jej označí jako vyřešený |
| `Gray +`, `Gray -` | Připravit všechny změny, vyjmout vše z přípravy |
| `Enter`, `F3` | Soubor vedle jeho druhé verze: připravený soubor vedle verze v HEAD, ostatní vedle připravené |
| `F4` | Upravit soubor |
| `Ctrl+Enter` | Commit |
| `Ctrl+R` | Znovu načíst pracovní strom |

Zprávu napište do řádku *Zpráva*, nebo celou v editoru Navigatoru tlačítkem *Zpráva*: tam ji uložte a okno si ji
převezme. Zaškrtněte *Opravit*, chcete-li místo nového commitu změnit poslední; prázdná zpráva se pak vyplní zprávou
posledního commitu. *Commit* je zašedlý, dokud není nic připraveno a není napsána zpráva. *Vrátit* po dotazu vrátí změny
souboru pod kurzorem (nebo celé skupiny, na jejím záhlaví); soubory, které git nesleduje, zůstanou nedotčeny.

Okno znovu načte pracovní strom pokaždé, když Navigator uloží soubor nebo dokončí kopírování, přesun či mazání.

Jiné zásuvné moduly mohou do nabídky *Git* okna přidat další způsoby, jak zprávu napsat: *Navrhnout zprávu (Asistent)*
zásuvného modulu assistant ji napíše podle toho, co je připraveno.

## Větve

Okno větví: jeho titulkem je aktuální větev, pak následuje *Nová větev*, *Přepnout na tag nebo revizi*, místní větve a
vzdálené větve. Výběrem větve se otevře, co s ní lze udělat:

- *Přepnout* přepne na ni. Vzdálená větev se přepne jako nová místní větev, která ji sleduje.
- *Nová větev z* vytvoří větev začínající v tomto místě a přepne na ni.
- *Sloučit do aktuální* ji sloučí do aktuální větve. Když se slučování zastaví na konfliktech, oznámí to okno: vyřešte
  je, připravte soubory v okně Commit a proveďte commit.
- *Přejmenovat* přejmenuje místní větev.
- *Odstranit* po dotazu odstraní místní větev. Větev, jejíž commity nejsou v žádné jiné větvi, se odstraní až po
  druhém dotazu.

Když git odmítne (například kvůli změnám v pracovním stromu, které by přepnutí přepsalo), zobrazí se jeho vlastní
zpráva. Po každé změně panely a otevřená okna zásuvného modulu znovu načtou repozitář.

## Stav v panelech

V pracovním stromu gitu končí každý soubor a adresář, který panel vypisuje, písmenem v barvách položek *VCS* v
`Volby > Barvy`:

| Písmeno | Význam |
|---|---|
| `M` | Změněný |
| `A` | Přidaný (připravený) |
| `D` | Smazaný |
| `R` | Přejmenovaný nebo zkopírovaný |
| `?` | Nesledovaný |
| `!` | Ignorovaný |
| `U` | Nesloučený: konflikt k vyřešení |

Adresář dostane nejsilnější písmeno z toho, co je pod ním změněno (`U`, pak `M`, `D`, `R`, `A`, `?`); ignorovaný soubor
o svém adresáři nic neříká. Titulek panelu uvádí větev a o kolik je před svou upstream větví a za ní (`main ↑2↓1`;
odpojená HEAD ukazuje svůj commit) a bublinová nápověda titulku říká totéž slovy. Větev ustoupí dřív, než by cesta byla
zkrácena tak, že by nešla přečíst.

Git se načítá po každém výpisu, ve vlastním vlákně zásuvného modulu, takže pomalý `git status` panel nikdy nezdrží.
Je-li zapnuta *Autoobnova panelů* (`Volby > Správce souborů > Nastavení`), je `git add` nebo `git commit` provedený mimo
Navigator vidět okamžitě. Čte se jen místní disk, nikdy archiv ani výpis *Hledání:*.

## Nastavení

`Volby > Nastavení > Git`:

| Nastavení | Co dělá |
|---|---|
| *Commitů načtených najednou* | Kolik commitů Historie načte |
| *Kreslit graf commitů* | Graf vedle předmětů |
| *Otevírat historii všech větví* | Historie začne historií všech větví, jinak aktuální větví |
| *Stav gitu* | Písmeno každého souboru a větev v panelech ([Stav v panelech](#stav-v-panelech)) |
