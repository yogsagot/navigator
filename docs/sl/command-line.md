# Zagon Navigatorja

Ukaz je `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` in `RIGHT` sta mapi, na kateri se odpreta plošči. Če je podana ena, se obe plošči odpreta tam; če ni nobene,
se obe odpreta v trenutni mapi. Vsaka je lahko naslov mesta, ki ni disk, na primer
`sftp://user@host/dir` ali `trash:///`, ali naslov, ki ga doda [vtičnik](plugins.md), na primer `ftp://host/`; glejte
[Mesta zunaj diska](drives.md).

Možnost, podana v ukazni vrstici, velja samo za to sejo. Prevlada nad [nastavitvami](settings.md) in se vanje
nikoli ne zapiše nazaj.

## Datoteke in mesta

| Možnost | Kaj naredi |
|---|---|
| `-e FILE`, `--edit FILE` | Ob zagonu odpre datoteko v [urejevalniku](editor.md). Podajte jo večkrat za več datotek. Ime, ki še ne obstaja, se ustvari ob shranjevanju |
| `--config PATH` | Bere in shranjuje nastavitve v drugo datoteko kot `~/.config/navigator/navigator.ini` |
| `--database PATH` | Hrani zgodovine in zaznamke v drugi datoteki kot `~/.local/state/navigator/navigator.db` |
| `--version` | Izpiše različico in kateri izvod Navigatorja je nameščen ter se konča |

Datoteke ob `navigator.ini` -- [uporabniški meni in povezave datotek](user-menu.md), bližnjice tipkovnice, palete --
se z `--config` ne premaknejo: ostanejo v `~/.config/navigator`.

## Barve in znaki

| Možnost | Kaj naredi |
|---|---|
| `--theme NAME` | Uporabi drugo barvno shemo |
| `--list-themes` | Izpiše imena barvnih shem in se konča |
| `--palette dos` | Prikaže vsako barvo, kot jo je prikazovala kartica VGA programa DOS Navigator, ne glede na terminalovo barvno shemo |
| `--palette terminal` | Šestnajst barv prepusti terminalovi barvni shemi |
| `--reprogram-palette` | Med delovanjem Navigatorja nastavi terminalovih šestnajst barv na barve DOS, za terminal, ki mu barv ni mogoče nastaviti drugače |
| `--colors DEPTH` | Koliko barv terminal prikaže: `mono`, `8`, `16`, `256` ali `truecolor`. `auto` se ravna po `$COLORTERM` in `$TERM` |
| `--glyphs SET` | Katere znake riše terminalova pisava: `ascii` riše okvirje z `+` in `-`, `unicode` riše okvirčke, `nerd` doda ikono ob vsakem imenu datoteke za pisavo Nerd Font. `auto` ugiba |
| `--marks LOOK` | Kako izgledajo potrditvena polja in izbirni gumbi: `dos` je `[X]` in `(•)`, `brackets` je `[✓]` in `(●)`, `boxes` nima oklepajev |
| `--charset NAME` | Nabor znakov terminala, ki ni UTF-8, na primer `koi8-r`, `cp866` ali `iso8859-2`. Brez njega se uporabi nabor jezikovne nastavitve |
| `--graphics HOW` | Kako pregledovalnik nariše sliko: `kitty`, `sixel` ali `none` za prikaz njenih bajtov. Brez njega se vpraša terminal |
| `--no-dim-modal` | Pusti to, kar je za pogovornim oknom, v polnih barvah, ne zatemnjeno; `--dim-modal` to spet vklopi |

[Tipke in barve](customizing.md#barve) povedo več o temah.

## Jezik in smer

| Možnost | Kaj naredi |
|---|---|
| `--language CODE` | Jezik napisov in sporočil, na primer `lv`, `ru`, `ja` ali `en`. Brez nje se uporabi nastavitev *Jezik*, sicer `$LANG` |
| `--direction auto` | Prezrcali zaslon, kadar se jezik piše od desne proti levi, kot hebrejščina ali arabščina. Brez možnosti se uporabi nastavitev *Smer besedila*, ki se začne s to vrednostjo |
| `--direction rtl` | Prezrcali zaslon ne glede na jezik, tako da se bere od desne proti levi |
| `--direction ltr` | Zaslona nikoli ne zrcali |
| `--bidi app` | Navigator besedilo od desne proti levi razporedi sam, preden ga pošlje. Brez možnosti se terminal prepozna in izbere pravi način |
| `--bidi words` | Vsaka beseda od desne proti levi se pošlje obrnjena, za terminal, kot je kitty, ki jo spet obrne |

Iste izbire so na strani [Vmesnik](settings.md#vmesnik) v nastavitvah.

## Ko gre kaj narobe

| Možnost | Kaj naredi |
|---|---|
| `--on-error dialog` | Nepričakovana napaka pokaže okno s podrobnostmi, vi pa lahko nadaljujete |
| `--on-error crash` | Nepričakovana napaka konča Navigator in izpiše podrobnosti |

V obeh primerih se napaka doda v `errors.log` ob zbirki podatkov: v `~/.local/state/navigator` ali v mapi, ki jo
določa `--database`. Isto izbiro ima stran [Sistem](settings.md#sistem) v nastavitvah.

## V Navigatorju

Če v Navigatorjevo ukazno vrstico vtipkate `nav`, se ne zažene druga kopija: sporoči, da Navigator že teče in da
se z `Ctrl+O` vrnete vanj.
