# Start af Navigator

Kommandoen er `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` og `RIGHT` er de mapper, de to paneler åbner på. Med den ene åbner begge paneler dér; uden nogen åbner begge
på den aktuelle mappe. Hver af dem kan være en adresse på et andet sted end disken, såsom
`sftp://user@host/dir` eller `trash:///`, eller en, som en [udvidelse](plugins.md) tilføjer, fx `ftp://host/`; se
[Andre steder end disken](drives.md).

Et tilvalg givet på kommandolinjen gælder kun for den session. Det går forud for
[indstillingerne](settings.md) og skrives aldrig tilbage til dem.

## Filer og steder

| Tilvalg | Hvad det gør |
|---|---|
| `-e FILE`, `--edit FILE` | Åbner filen i [editoren](editor.md) ved start. Angiv det flere gange for flere filer. Et navn, der endnu ikke findes, oprettes, når du gemmer |
| `--config PATH` | Læser og gemmer indstillingerne i en anden fil end `~/.config/navigator/navigator.ini` |
| `--database PATH` | Opbevarer historikker og bogmærker i en anden fil end `~/.local/state/navigator/navigator.db` |
| `--version` | Udskriver versionen og hvilken kopi af Navigator der er installeret, og afslutter |

De filer, der ligger ved siden af `navigator.ini` -- [brugermenuen og filtilknytningerne](user-menu.md), tastebindingerne,
paletterne -- flytter sig ikke med `--config`: de bliver i `~/.config/navigator`.

## Farver og tegn

| Tilvalg | Hvad det gør |
|---|---|
| `--theme NAME` | Bruger et andet farveskema |
| `--list-themes` | Udskriver farveskemaernes navne og afslutter |
| `--palette dos` | Viser hver farve, som DOS Navigators VGA-kort viste den, uanset terminalens eget farveskema |
| `--palette terminal` | Overlader de seksten farver til terminalens eget farveskema |
| `--reprogram-palette` | Sætter terminalens seksten farver til DOS's, mens Navigator kører, til en terminal, der ikke kan få farver på nogen anden måde |
| `--colors DEPTH` | Hvor mange farver terminalen viser: `mono`, `8`, `16`, `256` eller `truecolor`. `auto` retter sig efter `$COLORTERM` og `$TERM` |
| `--glyphs SET` | Hvilke tegn terminalens skrifttype tegner: `ascii` tegner rammer med `+` og `-`, `unicode` tegner kasser, `nerd` tilføjer et ikon ved hvert filnavn til en Nerd Font. `auto` gætter |
| `--marks LOOK` | Hvordan afkrydsningsfelter og radioknapper ser ud: `dos` er `[X]` og `(•)`, `brackets` er `[✓]` og `(●)`, `boxes` har ingen parenteser |
| `--charset NAME` | Tegnsættet på en terminal, der ikke er UTF-8, såsom `koi8-r`, `cp866` eller `iso8859-2`. Uden det bruges lokalitetens |
| `--graphics HOW` | Hvordan fremviseren tegner et billede: `kitty`, `sixel` eller `none` for at vise dets bytes. Uden det spørges terminalen |
| `--no-dim-modal` | Lader det, der ligger bag en dialogboks, stå i fuld farve i stedet for svagt; `--dim-modal` slår det til igen |

[Taster og farver](customizing.md#farver) har mere om temaer.

## Sprog og retning

| Tilvalg | Hvad det gør |
|---|---|
| `--language CODE` | Sproget for tekster og meddelelser, såsom `lv`, `ru`, `ja` eller `en`. Uden det bruges indstillingernes *Sprog*, ellers `$LANG` |
| `--direction auto` | Spejler skærmen, når sproget skrives fra højre mod venstre, såsom hebraisk eller arabisk. Uden tilvalget bruges indstillingernes *Tekstretning*, som starter som dette |
| `--direction rtl` | Spejler skærmen uanset sprog, så den læses fra højre mod venstre |
| `--direction ltr` | Spejler aldrig skærmen |
| `--bidi app` | Navigator sætter tekst fra højre mod venstre op selv, før den sendes. Uden tilvalget genkendes terminalen, og den rette måde vælges |
| `--bidi words` | Hvert ord fra højre mod venstre sendes vendt om, til en terminal som kitty, der vender det om igen |

De samme valg findes på siden [Brugerflade](settings.md#brugerflade) i indstillingerne.

## Når noget går galt

| Tilvalg | Hvad det gør |
|---|---|
| `--on-error dialog` | En uventet fejl viser en boks med detaljerne, og du kan fortsætte |
| `--on-error crash` | En uventet fejl afslutter Navigator og udskriver detaljerne |

Fejlen tilføjes under alle omstændigheder til `errors.log` ved siden af databasen: i `~/.local/state/navigator` eller i den
mappe, `--database` angiver. Siden [System](settings.md#system) i indstillingerne har det samme valg.

## Inde i Navigator

Hvis du skriver `nav` på Navigators egen kommandolinje, starter det ikke en anden kopi: det siger, at Navigator allerede
kører, og at `Ctrl+O` fører tilbage til den.
