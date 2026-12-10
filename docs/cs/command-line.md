# Spuštění Navigatoru

Příkaz se jmenuje `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` a `RIGHT` jsou adresáře, ve kterých se otevřou oba panely. Je-li uveden jeden, otevřou se v něm oba panely;
není-li uveden žádný, otevřou se oba v aktuálním adresáři. Kterýkoli z nich může být adresa jiného místa než disku,
například `sftp://user@host/dir` nebo `trash:///`, anebo adresa, kterou přidává [zásuvný modul](plugins.md), třeba `ftp://host/`; viz
[Jiná místa než disk](drives.md).

Volba zadaná na příkazovém řádku platí jen pro dané sezení. Má přednost před [nastavením](settings.md) a nikdy se
do něj nezapíše zpět.

## Soubory a místa

| Volba | Co dělá |
|---|---|
| `-e FILE`, `--edit FILE` | Otevře soubor při spuštění v [editoru](editor.md). Pro více souborů ji zadejte vícekrát. Název, který ještě neexistuje, se vytvoří při uložení |
| `--config PATH` | Čte a ukládá nastavení v jiném souboru než `~/.config/navigator/navigator.ini` |
| `--database PATH` | Uchovává historie a záložky v jiném souboru než `~/.local/state/navigator/navigator.db` |
| `--version` | Vypíše verzi a kterou kopii Navigatoru máte nainstalovanou, a skončí |

Soubory, které leží vedle `navigator.ini` -- [uživatelská nabídka a asociace souborů](user-menu.md), klávesové
zkratky, palety -- se s `--config` nepřesouvají: zůstávají v `~/.config/navigator`.

## Barvy a znaky

| Volba | Co dělá |
|---|---|
| `--theme NAME` | Použije jiné barevné schéma |
| `--list-themes` | Vypíše názvy barevných schémat a skončí |
| `--palette dos` | Zobrazí každou barvu tak, jak ji zobrazovala karta VGA DOS Navigatoru, bez ohledu na vlastní barevné schéma terminálu |
| `--palette terminal` | Ponechá šestnáct barev vlastnímu barevnému schématu terminálu |
| `--reprogram-palette` | Po dobu běhu Navigatoru nastaví šestnáct barev terminálu na barvy DOSu, pro terminál, kterému nelze barvy zadat jinak |
| `--colors DEPTH` | Kolik barev terminál zobrazuje: `mono`, `8`, `16`, `256` nebo `truecolor`. `auto` se řídí podle `$COLORTERM` a `$TERM` |
| `--glyphs SET` | Které znaky písmo terminálu kreslí: `ascii` kreslí rámy pomocí `+` a `-`, `unicode` kreslí rámečky, `nerd` přidá ke každému názvu souboru ikonu pro písmo Nerd Font. `auto` odhaduje |
| `--marks LOOK` | Jak vypadají zaškrtávací pole a přepínače: `dos` je `[X]` a `(•)`, `brackets` je `[✓]` a `(●)`, `boxes` nemá závorky |
| `--charset NAME` | Znaková sada terminálu, který nepoužívá UTF-8, například `koi8-r`, `cp866` nebo `iso8859-2`. Bez ní se použije znaková sada národního prostředí (locale) |
| `--graphics HOW` | Jak prohlížeč kreslí obrázek: `kitty`, `sixel`, nebo `none` pro zobrazení jeho bajtů. Bez ní se zeptá terminálu |
| `--no-dim-modal` | Ponechá to, co je za dialogovým oknem, v plných barvách, místo aby bylo potlačené; `--dim-modal` to opět zapne |

Více o motivech najdete v části [Klávesy a barvy](customizing.md#barvy).

## Jazyk a směr

| Volba | Co dělá |
|---|---|
| `--language CODE` | Jazyk popisků a zpráv, například `lv`, `ru`, `ja` nebo `en`. Bez ní se použije *Jazyk* z nastavení, jinak `$LANG` |
| `--direction auto` | Zrcadlí obrazovku, když se jazyk píše zprava doleva, například hebrejština nebo arabština. Bez této volby se použije *Směr textu* z nastavení, který má zpočátku tuto hodnotu |
| `--direction rtl` | Zrcadlí obrazovku bez ohledu na jazyk, takže se čte zprava doleva |
| `--direction ltr` | Obrazovku nikdy nezrcadlí |
| `--bidi app` | Navigator rozvrhne text psaný zprava doleva sám, než jej odešle. Bez této volby se terminál rozpozná a zvolí se správný způsob |
| `--bidi words` | Každé slovo psané zprava doleva se odešle obrácené, pro terminál, jako je kitty, který jej znovu otočí |

Tytéž volby jsou na stránce [Rozhraní](settings.md#rozhraní) nastavení.

## Když se něco pokazí

| Volba | Co dělá |
|---|---|
| `--on-error dialog` | Neočekávaná chyba zobrazí dialogové okno s podrobnostmi a můžete pokračovat |
| `--on-error crash` | Neočekávaná chyba ukončí Navigator a vypíše své podrobnosti |

V obou případech se chyba připíše do `errors.log` vedle databáze: v `~/.local/state/navigator`, nebo v adresáři,
který uvádí `--database`. Stránka [Systém](settings.md#systém) nastavení nabízí tutéž volbu.

## Uvnitř Navigatoru

Napsáním `nav` na vlastním příkazovém řádku Navigatoru se nespustí druhá kopie: oznámí, že Navigator už běží a že
se do něj vrátíte pomocí `Ctrl+O`.
