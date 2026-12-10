# Spustenie Navigatora

Príkaz je `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` a `RIGHT` sú adresáre, na ktorých sa otvoria dva panely. S jedným sa oba panely otvoria tam; bez
nich sa oba otvoria v aktuálnom adresári. Ktorýkoľvek môže byť adresa miesta inde než na disku, napríklad
`sftp://user@host/dir` alebo `trash:///`, prípadne adresa, ktorú pridáva [zásuvný modul](plugins.md), ako `ftp://host/`; pozri
[Iné miesta než disk](drives.md).

Voľba zadaná na príkazovom riadku platí iba pre danú reláciu. Má prednosť pred
[nastaveniami](settings.md) a nikdy sa do nich nezapisuje späť.

## Súbory a miesta

| Voľba | Čo robí |
|---|---|
| `-e FILE`, `--edit FILE` | Na začiatku otvorí súbor v [editore](editor.md). Zadajte ju viackrát pre viac súborov. Názov, ktorý ešte neexistuje, sa vytvorí pri uložení |
| `--config PATH` | Číta a ukladá nastavenia v inom súbore než `~/.config/navigator/navigator.ini` |
| `--database PATH` | Uchováva histórie a záložky v inom súbore než `~/.local/state/navigator/navigator.db` |
| `--version` | Vypíše verziu a ktorá kópia Navigatora je nainštalovaná, a skončí |

Súbory, ktoré sú vedľa `navigator.ini` -- [používateľská ponuka a asociácie súborov](user-menu.md), klávesové
skratky, palety -- sa s `--config` nepresúvajú: zostávajú v `~/.config/navigator`.

## Farby a znaky

| Voľba | Čo robí |
|---|---|
| `--theme NAME` | Použije inú farebnú schému |
| `--list-themes` | Vypíše názvy farebných schém a skončí |
| `--palette dos` | Zobrazí každú farbu tak, ako ju zobrazovala karta VGA v DOS Navigatore, bez ohľadu na farebnú schému terminálu |
| `--palette terminal` | Ponechá šestnásť farieb farebnej schéme samotného terminálu |
| `--reprogram-palette` | Nastaví šestnásť farieb terminálu na farby DOS, kým Navigator beží, pre terminál, ktorému sa farby nedajú zadať inak |
| `--colors DEPTH` | Koľko farieb terminál zobrazuje: `mono`, `8`, `16`, `256` alebo `truecolor`. `auto` sa riadi `$COLORTERM` a `$TERM` |
| `--glyphs SET` | Aké znaky kreslí písmo terminálu: `ascii` kreslí rámy pomocou `+` a `-`, `unicode` kreslí rámčeky, `nerd` pridá vedľa každého názvu súboru ikonu pre písmo Nerd Font. `auto` hádá |
| `--marks LOOK` | Ako vyzerajú začiarkavacie políčka a prepínače: `dos` je `[X]` a `(•)`, `brackets` je `[✓]` a `(●)`, `boxes` je bez zátvoriek |
| `--charset NAME` | Znaková sada terminálu, ktorý nie je UTF-8, napríklad `koi8-r`, `cp866` alebo `iso8859-2`. Bez nej sa použije sada národného prostredia |
| `--graphics HOW` | Ako prehliadač kreslí obrázok: `kitty`, `sixel`, alebo `none` na zobrazenie jeho bajtov. Bez nej sa terminál opýta |
| `--no-dim-modal` | Ponechá to, čo je za dialógovým oknom, v plnej farbe a nie matné; `--dim-modal` to znova zapne |

[Klávesy a farby](customizing.md#farby) majú o motívoch viac.

## Jazyk a smer

| Voľba | Čo robí |
|---|---|
| `--language CODE` | Jazyk popisov a hlásení, napríklad `lv`, `ru`, `ja` alebo `en`. Bez nej sa použije *Jazyk* z nastavení, inak `$LANG` |
| `--direction auto` | Zrkadlí obrazovku, keď sa jazyk píše sprava doľava, ako hebrejčina alebo arabčina. Bez voľby sa použije *Smer textu* z nastavení, ktorý začína ako toto |
| `--direction rtl` | Zrkadlí obrazovku bez ohľadu na jazyk, takže sa číta sprava doľava |
| `--direction ltr` | Nikdy nezrkadlí obrazovku |
| `--bidi app` | Navigator rozloží text písaný sprava doľava sám pred odoslaním. Bez voľby sa terminál rozpozná a zvolí sa správny spôsob |
| `--bidi words` | Každé slovo písané sprava doľava sa pošle obrátené, pre terminál ako kitty, ktorý ho otočí späť |

Rovnaké voľby sú na stránke [Rozhranie](settings.md#rozhranie) nastavení.

## Keď sa niečo pokazí

| Voľba | Čo robí |
|---|---|
| `--on-error dialog` | Neočakávaná chyba zobrazí okno s podrobnosťami a môžete pokračovať |
| `--on-error crash` | Neočakávaná chyba ukončí Navigator a vypíše podrobnosti |

Chyba sa v oboch prípadoch pridá do `errors.log` vedľa databázy: v `~/.local/state/navigator`, alebo v
adresári, ktorý určuje `--database`. Rovnakú voľbu má stránka [System](settings.md#systém) nastavení.

## Vnútri Navigatora

Napísanie `nav` na vlastnom príkazovom riadku Navigatora nespustí druhú kópiu: oznámi, že Navigator už
beží a že sa doň vráti `Ctrl+O`.
