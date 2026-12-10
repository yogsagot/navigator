# Prohlížeč

`F3` zobrazí soubor pod kurzorem, aniž by jej změnil. Otevře se okamžitě, ať je soubor jakkoli velký.

![Prohlížeč se souborem Pythonu: text je obarvený, místo v souboru je uvedeno na spodním rámu](shots/viewer.svg)

## Klávesy

| Klávesa | Co dělá |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Posouvá text |
| `F2` | Zalamuje dlouhé řádky, nebo zalamování vypne |
| `F4` | Přepíná mezi textem, hex a výpisem (dump) |
| `F5` | Přejde na adresu |
| `F6` | Změní znakový filtr |
| `F7` | Hledá; `Shift+F7` hledá znovu, `Ctrl+F7` pozpátku |
| `Shift+F3` | Zobrazí soubor Markdown, HTML nebo podobný vykreslený, nebo jako zdrojový text |
| `Shift+F4` | Upraví soubor |
| `Shift+F5` | Uloží soubor pod jiným názvem |
| `Shift+F6` | Zvolí kódování, ve kterém se text čte |
| `Ctrl+T` | Sleduje konec souboru, který roste |
| `Ctrl+G` | Zobrazí jen řádky, které odpovídají textu |
| `Alt+PgDn` | Zobrazí seznam dříve prohlížených souborů |
| `Esc`, `F3` | Zavře prohlížeč |

![Týž soubor v režimu hex: posun, bajty a znaky, které představují](shots/viewer-hex.svg)

Tytéž příkazy jsou v nabídce *Zobrazit*, která je na liště nabídek, dokud je prohlížeč otevřený.

V režimu hex můžete bajty měnit: přepište je šestnáctkovými číslicemi, nebo stiskněte `Tab` a pište znaky.
`Shift+F2` zapíše změny do souboru.

## Otevření souboru

| Klávesa nebo položka | Co dělá |
|---|---|
| `F3`, *Soubor > Zobrazit > Jak je* | Zobrazí soubor pod kurzorem tak, jak se jeho druh zobrazuje nejlépe (viz níže) |
| `Alt+F3`, *Soubor > Zobrazit > Alternativní prohlížeč* | Zobrazí jej v prohlížeči Navigatoru, nikdy jako tabulku, archiv ani programem z `viewers.ini` |
| *Soubor > Zobrazit > Jako text*, *Jako hex* | Otevře prohlížeč v režimu textu, nebo hex |
| *Soubor > Zobrazit > Jako databáze* | Otevře soubor dBase nebo SQLite jako [tabulku](#tabulky), ať se jmenuje jakkoli |
| *Soubor > Zobrazit > Jako tabulka* | Otevře soubor CSV nebo TSV jako tabulku |
| *Soubor > Zobrazit > Otevřít* | Zobrazí soubor, který zvolíte v [dialogovém okně pro výběr souboru](dialogs.md#výběr-souboru), bez potřeby správce souborů |
| `Alt+PgDn` | Zobrazí soubor ze seznamu dříve prohlížených souborů |

`F3` otevře soubor dBase, SQLite nebo CSV jako tabulku a vstoupí do archivu, stejně jako `Enter`. Jinak, pokud
`viewers.ini` pro soubor uvádí program, zobrazí jej tento program ([asociace souborů](user-menu.md#asociace-souborů));
jinak jej zobrazí prohlížeč Navigatoru. Když je na stránce [Systém](settings.md#systém) nastavení zrušeno
zaškrtnutí volby *Interní prohlížeč*, spustí `F3` program z `viewers.ini`, jinak `$PAGER`.

`F3` na adresáři spočítá velikost všeho, co obsahuje.

## Co zobrazuje zvláštním způsobem

Některé soubory se zobrazují jinak než jako jejich text. `Shift+F3` nebo *Zobrazit > Vykreslený pohled* přepíná
mezi tímto zobrazením a vlastním textem souboru; značka na spodním rámu, například `{Markdown}`, je přeškrtnutá,
dokud vidíte text, a kliknutí na ni také přepíná.

![Soubor Markdown zobrazený jako stránka: podtržený nadpis, odstavec, seznam s odrážkami a tabulka, a na spodním rámu {Markdown}](shots/markup-view.svg)

- **Markdown a HTML** se zobrazují jako stránka: nadpisy, seznamy, tabulky, citace a bloky kódu
  jsou rozvržené a odstavce zalomené na šířku okna. Váš terminál může odkaz na stránce otevřít. Hledání pomocí
  `F7` prohledává text samotného souboru a ukáže místo na stránce.
- Se [zásuvným modulem](plugins.md) *documents* se jako stránka zobrazují i **soubory reStructuredText, EPUB, Word a OpenDocument**
  a **PDF** jako svůj text, stránku po stránce: obrázky v něm jsou vynechány a `F7` nenajde text PDF, který je v
  souboru zabalený.
- **Grafika ANSI** (`.ans`) se vykreslí ve vlastních barvách, jak ji kreslila obrazovka DOSu nebo BBS: její bloky a
  čáry z kódové stránky 437, jejích šestnáct barev VGA a její pohyby kurzoru. `Shift+F3` místo toho ukáže její řídicí
  kódy.
- **Obrázek** se na terminálu, který umí obrázky kreslit, vykreslí jako obrázek, pomocí grafického protokolu
  kitty nebo sixel. Většina druhů obrázků potřebuje balíček Pythonu Pillow (`pip install navigator-fm[images]`);
  bez něj se vykreslí jen PNG na kitty. Jinde se zobrazí bajty obrázku. `--graphics` na
  [příkazovém řádku](command-line.md#barvy-a-znaky) určuje, co terminál umí, když se dotaz na něj nepovede.
- **JSON, YAML, TOML, XML a seznamy vlastností (property lists)** se otevřou jako text a `Shift+F3` je zobrazí
  jako [datový strom](#datový-strom).
- **Soubory dBase, SQLite a CSV** se otevřou jako [tabulka](#tabulky) záznamů ve vlastním okně.

Soubor větší než 4 MB nebo obrázek větší než 64 MB se zobrazí jako svůj text. Nastavení
[Typy prohlížeče](settings.md#typy-prohlížeče) určuje, které druhy se zobrazují zvláštním způsobem a podle kterých
masek souborů.

## Rychlé zobrazení

`Ctrl+Q` zobrazí soubor pod kurzorem na místě druhého panelu a sleduje kurzor, jak se pohybuje. `Tab` přesune
klávesnici do zobrazení, kde fungují klávesy prohlížeče.

![Rychlé zobrazení na místě pravého panelu: text souboru LICENSE pod kurzorem levého panelu](shots/quick-view.svg)

## Hledání

`F7` prohledá soubor. `Shift+F7` hledá znovu a `Ctrl+F7` hledá pozpátku.

![Dialogové okno Hledat prohlížeče: text, týž text jako šestnáctkové bajty, volby a směr](shots/viewer-find.svg)

- *Hledat* je text, který se hledá. *Hex* je totéž hledání zapsané jako bajty šestnáctkovými číslicemi; pište do
  toho řádku, který se lépe hodí k tomu, co hledáte.
- *Rozlišovat velikost* rozlišuje velká a malá písmena.
- *Celá slova* přeskočí text tam, kde je součástí delšího slova.
- *Směr*: *Vpřed* ke konci souboru, nebo *Vzad* k jeho začátku.

Hledání ve velkém souboru ukazuje svůj průběh a tlačítko *Zastavit*, `Esc` nebo `Enter` je ukončí.

## Přechod na adresu

`F5` v režimu hex se zeptá na adresu (pole *Adresa*), tedy pozici v souboru zapsanou šestnáctkově, a zobrazí
soubor od tohoto místa.

## Filtrování řádků

`Ctrl+G` nebo *Zobrazit > Filtrovat řádky* zobrazí jen řádky, které obsahují zadaný text.

![Dialogové okno Filtr řádků: text error a volby Regulární výraz, Rozlišovat velikost a Invertovat](shots/filter-lines.svg)

- *Regulární výraz* bere text jako regulární výraz.
- *Rozlišovat velikost* rozlišuje velká a malá písmena.
- *Invertovat (neodpovídající řádky)* zobrazí řádky, které text neobsahují.

## Datový strom

`Shift+F3` na souboru JSON, YAML, TOML, XML nebo seznamu vlastností zobrazí jeho data jako strom a další `Shift+F3`
se vrátí k textu. Řádek dole je cesta k uzlu pod kurzorem.

![Datový strom souboru JSON: jeho klíče a hodnoty, otevřené větve panels a servers a dole .panels, cesta k uzlu pod kurzorem](shots/data-tree.svg)

| Klávesa | Co dělá |
|---|---|
| `F7` | Hledá v klíčích a hodnotách; `Shift+F7` hledá znovu |
| `Ctrl+S` | Najde klíč během psaní |
| `Ctrl+Ins` | Zkopíruje cestu k uzlu do schránky |
| `Ctrl+Shift+C` | Zkopíruje hodnotu uzlu do schránky |
| `Shift+F4` | Upraví soubor |
| `Esc` | Zavře okno |

Nabídka *Data* obsahuje tytéž příkazy a navíc *Rozbalit vše*.

## Hledání v tabulce

`F7` v tabulce hledá text v záznamech. `Shift+F7` hledání zopakuje.

- *Hledaný text* je text, který se hledá.
- *Rozlišovat velikost* rozlišuje velká a malá písmena.
- *Rozsah*: *V aktuálním poli* hledá jen ve sloupci, ve kterém je kurzor, *Ve všech polích* v každém sloupci.
- *Směr*: *Vpřed* od kurzoru k poslednímu záznamu, *Vzad* k prvnímu, nebo *Celá oblast* od prvního záznamu dál.

## Tabulky

Soubor dBase, SQLite nebo CSV se otevře jako tabulka záznamů.

![Soubor CSV jako tabulka: řádek záhlaví s pěti sloupci a osm záznamů, na spodním rámu 1/8](shots/table-view.svg)

- `F2` zobrazí strukturu tabulky: její pole a jejich typy.
- `F3` na poli typu memo zobrazí text poznámky v dialogovém okně, kde fungují klávesy prohlížeče.
- `F6` na souboru SQLite se zeptá na dotaz. Spustí se jen dotaz, který čte; soubor se nikdy nezmění.
- `Shift+F6` na souboru CSV nebo TSV nastaví, jak se dělí na buňky: *Oddělovač* (*Čárka*, *Středník*,
  *Tabulátor*, *Svislá čára*, nebo *Jiný* se znakem zapsaným vedle), zda *První řádek je záhlaví*, a
  *Kódování*.
