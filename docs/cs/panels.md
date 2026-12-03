# Panely

Správce souborů zobrazuje vedle sebe dva panely, z nichž každý vypisuje soubory jednoho adresáře. Jeden z nich je
aktivní: má pruh kurzoru, příkazy pracují s jeho soubory a jako místo pro výsledek obvykle nabízejí adresář
druhého panelu.

![Panel: nejprve adresáře, pak soubory s velikostmi a tři řádky o souboru pod kurzorem](shots/panel.svg)

## Pohyb

| Klávesa | Co dělá |
|---|---|
| `Tab` | Přepne do druhého panelu |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Posouvají kurzor |
| `Enter` | Vstoupí do adresáře nebo archivu, spustí program nebo otevře soubor |
| `Backspace`, `Ctrl+PgUp` | Přejde do nadřazeného adresáře |
| `Ctrl+\` | Přejde do kořenového adresáře |
| `Ctrl+R` | Znovu načte adresář |
| `Alt+Backspace` | Vypíše adresáře, ve kterých jste byli |
| `Alt+=` | Zobrazí stejný adresář ve druhém panelu |
| `Ctrl+U` | Prohodí oba panely |

Psaní písmen zapisuje do příkazového řádku pod panely; viz [příkazový řádek](console.md).

Panel svůj adresář znovu načte sám, když se v něm něco změní.

## Zobrazení

`Ctrl+Y` přepíná mezi třemi zobrazeními panelu:

![Panel v podrobném zobrazení: název, velikost, atributy a datum každého souboru ve sloupcích](shots/panel-detailed.svg)

- *Jednoduchý*: názvy a velikosti.
- *Podrobný*: názvy s velikostí, atributy, vlastníkem a datem ve sloupcích. `Alt+K` vybírá sloupce.
- *Seznam*: jen názvy, v několika sloupcích.

V jednoduchém a podrobném zobrazení posouvají `Left` a `Right` dlouhé názvy. V podrobném zobrazení kliknutí na
záhlaví sloupce seřadí podle tohoto sloupce a druhé kliknutí pořadí obrátí.

`Ctrl+H` zobrazí nebo skryje skryté soubory a `Alt+I` zobrazí nebo skryje řádky pod výpisem.

## Řazení

`Alt+B` vybírá pořadí panelu: podle názvu, přípony, velikosti, času, atributů, vlastníka nebo typu, vždy v obou
směrech, nebo bez řazení. Adresáře se vypisují před soubory.

## Označování souborů

Příkazy pracují s označenými soubory, nebo se souborem pod kurzorem, když žádný označený není.

| Klávesa | Co dělá |
|---|---|
| `Ins`, nebo `Space` při prázdném příkazovém řádku | Označí soubor nebo zruší jeho označení a posune se dolů |
| `Gray +` | Označí soubory odpovídající masce |
| `Gray -` | Zruší označení souborů odpovídajících masce |
| `Gray *` | Obrátí označení |
| `Ctrl+A` | Označí vše |

Myší: prostřední tlačítko soubor označí a tažení s ním označí každý soubor, přes který přejdete. `Shift` nebo
`Ctrl` s levým kliknutím označí soubory od kurzoru po soubor, na který jste klikli.

Řádky pod výpisem uvádějí, kolik souborů je označeno a jakou mají celkovou velikost.

## Rychlé hledání

`Ctrl+S` zahájí hledání podle názvu: napište první písmena a kurzor přejde na první název, který jimi začíná.
Další `Ctrl+S` přejde na další. `Esc` hledání ukončí; jakákoli jiná klávesa je ukončí a udělá to, co dělá
obvykle, takže `Enter` vstoupí rovnou do nalezeného adresáře.

## Kopírování přes schránku

`Ctrl+C` zkopíruje výběr a `Ctrl+X` jej vyjme; `Ctrl+V` v jiném adresáři tam soubory vloží a ptá se stejně jako
[Kopírování a přesun](file-operations.md#kopírování-a-přesun). `Esc` soubory zapomene. Tyto klávesy pracují s panelem,
dokud je příkazový řádek prázdný.

## Druhá strana

Strana, která není aktivní, může místo panelu zobrazovat něco jiného:

| Klávesa | Co zobrazí |
|---|---|
| `Ctrl+T` | Strom adresářů |
| `Ctrl+Q` | Rychlé zobrazení souboru pod kurzorem |
| `Ctrl+L` | [Informace](#informační-panel) o adresáři, disku a souboru pod kurzorem |

Stejná klávesa vrátí panel zpět. `Ctrl+F1` a `Ctrl+F2` skryjí levou a pravou stranu, `Ctrl+P` skryje stranu,
která není aktivní, a `Alt+Left` a `Alt+Right` posouvají předěl mezi stranami.

`Alt+F12` přepne na Millerovy sloupce: řadu úzkých sloupců, jeden pro každý adresář na cestě, s náhledem toho, co
je pod kurzorem.

![Millerovy sloupce: adresář src, v něm adresář navkit se souborem widget.py pod kurzorem a začátek textu widget.py](shots/miller.svg)

## Informační panel

`Ctrl+L` umístí informace o aktivním panelu na místo druhého panelu a další `Ctrl+L` panel vrátí zpět. Sleduje
aktivní panel, jak se v něm pohybujete:

![Informační panel: adresář a jeho součty, soubor pod kurzorem s typem, velikostí, časy, atributy, vlastníkem a odkazy, velikost disku, volné místo a jmenovka a paměť](shots/info-panel.svg)

- název adresáře a kolik souborů obsahuje a jakou mají velikost;
- soubor pod kurzorem: jeho typ, velikost, časy, atributy, vlastník, počet odkazů a inode. Obrázek, zvuk, video,
  PDF a program dostanou víc: rozměry v pixelech, délku, proudy, stránky nebo knihovny, které program potřebuje.
  To, co dostane zvuk nebo video, vyžaduje `ffprobe` z FFmpeg;
- souborový systém, na kterém adresář leží: jeho velikost, volné místo a zařízení nebo jmenovka. Na serveru
  server a způsob spojení; v archivu archiv;
- paměť počítače, kolik jí programy ještě mohou použít a kolik zabírá sám Navigator;
- informační soubor adresáře, `DirInfo` nebo `File_ID.DIZ`, pokud existuje.

Když se vše nevejde, `Tab` do něj přesune klávesnici, takže jej lze posouvat šipkami, `PgUp` a `PgDn`; posouvá
jej i kolečko myši. Stránka [Info panel](settings.md#info-panel) v nastavení vybírá, které řádky se zobrazují.

## Více správců souborů

`Ctrl+F3` otevře další okno správce souborů. Přecházení mezi okny popisuje stránka [Okna](windows.md).

## Masky souborů

Několik dialogových oken přijímá masku souborů. Maska je jeden nebo více vzorů oddělených `;`, kde `*` zastupuje
libovolný text a `?` jeden libovolný znak. Vzor začínající `-` vylučuje to, čemu odpovídá, a o názvu rozhoduje
poslední vzor, který mu odpovídá: `*;-*.bak` jsou všechny soubory kromě záloh.

## Volby panelu

`Alt+S`, neboli *Panel > Nastavení panelu*, nastavuje, jak aktivní panel vypisuje své soubory. Tytéž volby pro
každý nový panel jsou na stránce *Výchozí panely* v [nastavení](settings.md#výchozí-panely).

- *Řadit podle* vybírá pořadí: podle názvu, přípony, velikosti, času, atributů, vlastníka nebo typu, nebo bez
  řazení. *Obrácené pořadí* je obrátí.
- *Velikost adresářů* spočítá velikost každého adresáře a zobrazí ji.
- *Aktuální soubor*, *Vybrané soubory*, *Celkem* a *Volné místo* vybírají řádky zobrazené pod výpisem.
- *Zvýraznění souborů* barví soubory podle jejich typu.
- *Spustitelné první* a *Archivy první* vypisují tyto soubory před ostatními.
- *Maska soub.* omezí panel na soubory odpovídající [masce](#masky-souborů).

## Filtr

`Alt+Del`, neboli *Panel > Označení > Rozšířený filtr*, vybírá, které soubory panel zobrazí, podle jejich přípon.
Dialogové okno vypisuje `*` a po jedné masce pro každou příponu nalezenou v adresáři.

![Dialogové okno Filtr: po jedné masce pro každou příponu v adresáři, dvě z nich označené](shots/filter.svg)

- `Space` nebo `Ins` označí masku a přejde na další. `+` označí všechny, `-` žádnou a `*` označení obrátí.
- *Zobrazit* nechá panel zobrazit označené masky, nebo masku pod kurzorem, když žádná označená není.
- *Skrýt* nechá panel je vynechat.
- *Zavřít* zavře dialogové okno. Po *Zobrazit* a *Skrýt* zůstává otevřené, takže můžete vybírat dál.

Výběr `*` opět zobrazí vše.

## Hledání souborů

`Alt+F7`, neboli *Soubor > Hledat*, hledá soubory podle názvu a podle toho, co obsahují.

![Dialogové okno Hledat soubor: maska souborů, hledaný text, volby a rozsah](shots/find-file.svg)

- *Maska soub.* určuje, jaké názvy se hledají. Prosté slovo bez `*` a bez tečky najde každý název, který jím
  začíná.
- *Hledaný text* omezí hledání na soubory, které text obsahují. Ponechte jej prázdný, chcete-li hledat jen podle
  názvu.

### Volby

- *Rozšířené hledání* uplatní i omezení nastavená tlačítkem *Podmínky*.
- *Rozlišovat velikost* rozlišuje v textu velká a malá písmena.
- *Rekurzivní hledání* hledá i v podadresářích.
- *Celá slova* přeskočí text, který je součástí delšího slova.
- *Regulární výraz* čte text jako regulární výraz, porovnávaný přes více řádků.

### Rozsah

- *Celý disk* prohledá celý disk, na kterém panel je.
- *Aktuální adresář* prohledá adresář panelu.
- *Všechny disky* prohledá všechny disky.

### Výsledky

Nalezené soubory se vypíší v panelu s titulkem *Hledání:* a maskou. Můžete je tam prohlížet, upravovat, kopírovat
a mazat jako jakékoli jiné soubory; řádek pod panelem uvádí, ve kterém adresáři každý z nich je. `Enter` na `..`
se vrátí do adresáře, ze kterého jste hledali.

### Rozšířené hledání

Tlačítko *Podmínky* nastavuje omezení, která platí, když je zaškrtnuto *Rozšířené hledání*:

- *Datum po* a *Datum před* omezují soubory podle toho, kdy byly změněny. Data se píší ve tvaru
  rok-měsíc-den, například `2026-01-31`.
- *Velikost větší než* a *Velikost menší než* je omezují podle velikosti.
- *Druh* je omezí na spustitelné soubory, symbolické odkazy, skryté soubory, soubory jen pro čtení nebo
  nefunkční odkazy.

*Vymazat vše* odstraní všechna omezení.

### Nahrazení v souborech

`Alt+Shift+F7` otevře stejné dialogové okno s jedním řádkem navíc, *Nahradit za*. Najde soubory stejným způsobem
a v každém z nich text nahradí.

## Vytvoření souboru se seznamem

`Alt+L`, neboli *Panel > Vytvořit seznam souborů*, zapíše názvy označených souborů do textového souboru.

![Dialogové okno Vytvořit soubor se seznamem: název seznamu, akce pro každý soubor a dvě volby](shots/make-list.svg)

- *Název soub.* je soubor, který se zapíše. Pokud již existuje, budete dotázáni, zda jej nahradit, nebo připsat na
  jeho konec.
- *Akce*, je-li vyplněna, udělá ze seznamu skript: jeden řádek na soubor, s názvem souboru vloženým do zadaného
  textu. Více řádků na soubor se odděluje `;`.
- *Ukládat do seznamu cesty* zapíše celou cestu každého souboru, nejen jeho název.
- *Cesty jen tam, kde je třeba* zapíše cestu jen u souboru, který není ve vlastním adresáři souboru se seznamem.

V akci zastupují tyto znaky části názvu každého souboru:

| Napíšete | Stane se z toho |
|---|---|
| `!` | Název bez přípony |
| `.!` | Přípona i s tečkou |
| `!\` | Adresář souboru, zakončený `/` |
| `!/` | Adresář souboru, bez koncového `/` |
| `!!` | Znak `!` |

Akci bez žádného z nich se na konec přidá název souboru: z `cp` se stane `cp name`.

## Označení skupiny

`Gray +` označí soubory panelu odpovídající [masce souborů](#masky-souborů) a `Gray -` jejich označení zruší. V
nabídce *Panel* jsou to také položky *Označit skupinu* a *Zrušit označení skupiny*.

![Dialogové okno Označit s maskou souborů a volbou Kromě masky](shots/select-group.svg)

*Kromě masky* masku obrátí: označí se, nebo se zruší označení souborů, kterým maska neodpovídá.

## Nastavení sloupců

`Alt+K`, neboli *Panel > Nastavit sloupce*, vybírá, co podrobné zobrazení ukazuje vedle každého názvu: *Velikost*,
*Atributy*, *Odkazy*, *Vlastník* a *Datum*.

![Dialogové okno Nastavení sloupců se zaškrtnutými volbami Velikost a Datum](shots/columns-setup.svg)

- *OK* zobrazí zaškrtnuté sloupce.
- *Stručně* zobrazí jen názvy.
- *Plně* zobrazí všechny sloupce kromě sloupce *Odkazy*.

Sloupce, se kterými nový panel začíná, jsou na stránce [Sloupce](settings.md#sloupce) v nastavení.

## Hledání duplikátů

*Panel > Najít duplikáty* hledá pod adresářem panelu soubory se stejným obsahem a vypíše je v panelu, jako to
dělá hledání.

![Dialogové okno Najít duplikáty: maska souborů pro obrázky, minimální velikost a zaškrtnutá volba Hledat v podadresářích](shots/find-duplicates.svg)

- *Maska soub.* vybírá, které soubory se porovnávají.
- *Min. velikost* vynechá menší soubory.
- *Hledat v podadresářích* hledá i v adresářích níže.

Skupiny, které plýtvají nejvíce místem, jsou první, a soubory jedné skupiny zůstávají pohromadě, ať je panel
řazen podle čehokoli. Nic není označeno: označte kopie, které nechcete, a smažte je klávesou `F8`. Symbolické
odkazy se přeskakují a dva pevně propojené názvy jednoho souboru se za duplikáty nepovažují.

## Výstup příkazu do panelu

`Alt+Y`, neboli *Panel > Výstup příkazu do panelu*, spustí v adresáři panelu příkaz shellu a jako výpis panelu
zobrazí soubory, které vypíše, jeden název souboru na řádek. Je určen pro příkazy, které odpovídají na otázku
„které soubory?“:

![Dialogové okno Výstup příkazu do panelu se zadaným příkazem git ls-files --modified](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Příkazový řádek začínající `|` udělá totéž bez dialogového okna.

## Historie adresářů

`Alt+BkSp`, neboli *Panel > Historie adresářů*, vypíše adresáře, ve kterých panely byly, poslední jako první.
*Přejít* otevře adresář pod kurzorem v aktivním panelu a *Odstranit záznam* jej ze seznamu odstraní.

![Dialogové okno Historie adresářů: sedm adresářů, naposledy navštívený první, a tlačítka Přejít, Odstranit záznam a Storno](shots/directory-history.svg)

## Zapamatování adresáře

*Panel > Zapamatovat pro tento adresář* uchová řazení, zobrazení a masku souborů, které panel právě ukazuje, a
použije je pokaždé, když je panel v tomto adresáři. *Také pro jeho podadresáře* zobrazí stejně i každý adresář
níže, pokud není zapamatován sám pro sebe.

*Seznam zapamatovaných adresářů* zobrazí zapamatované adresáře. `Enter` do jednoho z nich přejde a `Del` jej
zapomene.
