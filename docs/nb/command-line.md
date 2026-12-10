# Starte Navigator

Kommandoen er `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` og `RIGHT` er mappene de to panelene åpnes på. Med én av dem åpnes begge panelene der; uten noen åpnes
begge på gjeldende mappe. Hver av dem kan være en adresse til et annet sted enn disken, for eksempel
`sftp://user@host/dir` eller `trash:///`, eller en som et [programtillegg](plugins.md) legger til, som `ftp://host/`; se
[Andre steder enn disken](drives.md).

Et valg gitt på kommandolinjen gjelder bare for den økten. Det går foran [innstillingene](settings.md) og skrives
aldri tilbake til dem.

## Filer og steder

| Valg | Hva det gjør |
|---|---|
| `-e FILE`, `--edit FILE` | Åpner filen i [redigereren](editor.md) ved start. Gi det flere ganger for flere filer. Et navn som ikke finnes ennå, lages når du lagrer |
| `--config PATH` | Leser og lagrer innstillingene i en annen fil enn `~/.config/navigator/navigator.ini` |
| `--database PATH` | Lagrer historikkene og bokmerkene i en annen fil enn `~/.local/state/navigator/navigator.db` |
| `--version` | Skriver ut versjonen og hvilken kopi av Navigator som er installert, og avslutter |

Filene som ligger ved siden av `navigator.ini` -- [brukermenyen og filtilknytningene](user-menu.md), tastebindingene
og palettene -- flytter seg ikke med `--config`: de blir i `~/.config/navigator`.

## Farger og tegn

| Valg | Hva det gjør |
|---|---|
| `--theme NAME` | Bruker et annet fargeskjema |
| `--list-themes` | Skriver ut navnene på fargeskjemaene, og avslutter |
| `--palette dos` | Viser hver farge slik DOS Navigators VGA-kort viste den, uansett terminalens eget fargeskjema |
| `--palette terminal` | Overlater de seksten fargene til terminalens eget fargeskjema |
| `--reprogram-palette` | Setter terminalens seksten farger til DOS' mens Navigator kjører, for en terminal som ikke kan få farger på noen annen måte |
| `--colors DEPTH` | Hvor mange farger terminalen viser: `mono`, `8`, `16`, `256` eller `truecolor`. `auto` går etter `$COLORTERM` og `$TERM` |
| `--glyphs SET` | Hvilke tegn terminalens skrifttype tegner: `ascii` tegner rammer med `+` og `-`, `unicode` tegner bokser, `nerd` legger til et ikon ved siden av hvert filnavn for en Nerd Font. `auto` gjetter |
| `--marks LOOK` | Hvordan avmerkingsbokser og alternativknapper ser ut: `dos` er `[X]` og `(•)`, `brackets` er `[✓]` og `(●)`, `boxes` har ingen klammer |
| `--charset NAME` | Tegnsettet til en terminal som ikke er UTF-8, for eksempel `koi8-r`, `cp866` eller `iso8859-2`. Uten det brukes språkmiljøets |
| `--graphics HOW` | Hvordan visningen tegner et bilde: `kitty`, `sixel`, eller `none` for å vise bytene. Uten det blir terminalen spurt |
| `--no-dim-modal` | La det som ligger bak en dialogboks beholde full farge, i stedet for å dimmes; `--dim-modal` slår det på igjen |

[Taster og farger](customizing.md#farger) har mer om fargeskjemaer.

## Språk og retning

| Valg | Hva det gjør |
|---|---|
| `--language CODE` | Språket for bildetekster og meldinger, for eksempel `lv`, `ru`, `ja` eller `en`. Uten det brukes *Språk* i innstillingene, ellers `$LANG` |
| `--direction auto` | Speilvender skjermen når språket skrives fra høyre til venstre, for eksempel hebraisk eller arabisk. Uten valget brukes *Tekstretning* i innstillingene, som starter som dette |
| `--direction rtl` | Speilvender skjermen uansett språk, slik at den leses fra høyre til venstre |
| `--direction ltr` | Speilvender aldri skjermen |
| `--bidi app` | Navigator legger ut tekst som skrives fra høyre til venstre selv før den sendes. Uten valget gjenkjennes terminalen og riktig måte velges |
| `--bidi words` | Hvert ord som skrives fra høyre til venstre sendes snudd, for en terminal som kitty som snur det igjen |

De samme valgene finnes på siden [Grensesnitt](settings.md#grensesnitt) i innstillingene.

## Når noe går galt

| Valg | Hva det gjør |
|---|---|
| `--on-error dialog` | En uventet feil viser en boks med detaljene, og du kan fortsette |
| `--on-error crash` | En uventet feil avslutter Navigator og skriver ut detaljene |

Uansett legges feilen til i `errors.log`, ved siden av databasen: i `~/.local/state/navigator`, eller i mappen
`--database` nevner. Siden [System](settings.md#system) i innstillingene har det samme valget.

## Inne i Navigator

Å skrive `nav` på Navigators egen kommandolinje starter ikke en ny kopi: den sier at Navigator allerede kjører
og at `Ctrl+O` tar deg tilbake til det.
