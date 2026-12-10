# Navigator starten

De opdracht is `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` en `RIGHT` zijn de mappen waarop de twee panelen openen. Met één openen beide panelen daar; met geen openen
beide op de huidige map. Elk van beide kan een adres zijn van een plaats buiten de schijf, zoals
`sftp://user@host/dir` of `trash:///`, of een die een [plug-in](plugins.md) toevoegt, zoals `ftp://host/`; zie
[Plaatsen buiten de schijf](drives.md).

Een optie die op de opdrachtregel wordt gegeven, geldt alleen voor die sessie. Ze gaat boven de
[instellingen](settings.md) en wordt er nooit naar teruggeschreven.

## Bestanden en plaatsen

| Optie | Wat ze doet |
|---|---|
| `-e FILE`, `--edit FILE` | Opent het bestand bij het starten in de [editor](editor.md). Geef de optie meer dan eens voor meer bestanden. Een naam die nog niet bestaat, wordt aangemaakt wanneer u opslaat |
| `--config PATH` | Leest en bewaart de instellingen in een ander bestand dan `~/.config/navigator/navigator.ini` |
| `--database PATH` | Bewaart de geschiedenissen en bladwijzers in een ander bestand dan `~/.local/state/navigator/navigator.db` |
| `--version` | Drukt de versie af en welke kopie van Navigator is geïnstalleerd, en sluit af |

De bestanden die naast `navigator.ini` staan -- het [gebruikersmenu en de bestandskoppelingen](user-menu.md), de
toetsenbindingen, de paletten -- verhuizen niet mee met `--config`: ze blijven in `~/.config/navigator`.

## Kleuren en tekens

| Optie | Wat ze doet |
|---|---|
| `--theme NAME` | Gebruikt een ander kleurenschema |
| `--list-themes` | Drukt de namen van de kleurenschema's af, en sluit af |
| `--palette dos` | Toont elke kleur zoals de VGA-kaart van DOS Navigator die toonde, ongeacht het eigen kleurenschema van de terminal |
| `--palette terminal` | Laat de zestien kleuren over aan het eigen kleurenschema van de terminal |
| `--reprogram-palette` | Zet de zestien kleuren van de terminal op die van DOS zolang Navigator draait, voor een terminal die op geen andere manier kleuren kan krijgen |
| `--colors DEPTH` | Hoeveel kleuren de terminal toont: `mono`, `8`, `16`, `256` of `truecolor`. `auto` gaat af op `$COLORTERM` en `$TERM` |
| `--glyphs SET` | Welke tekens het lettertype van de terminal tekent: `ascii` tekent kaders met `+` en `-`, `unicode` tekent vakken, `nerd` zet een pictogram naast elke bestandsnaam voor een Nerd Font. `auto` raadt |
| `--marks LOOK` | Hoe selectievakjes en keuzerondjes eruitzien: `dos` is `[X]` en `(•)`, `brackets` is `[✓]` en `(●)`, `boxes` heeft geen haakjes |
| `--charset NAME` | De tekenset van een terminal die geen UTF-8 is, zoals `koi8-r`, `cp866` of `iso8859-2`. Zonder deze optie wordt die van de locale gebruikt |
| `--graphics HOW` | Hoe de viewer een afbeelding tekent: `kitty`, `sixel`, of `none` om de bytes ervan te tonen. Zonder deze optie wordt het de terminal gevraagd |
| `--no-dim-modal` | Laat wat achter een dialoogvenster ligt in volle kleur, in plaats van vaag; `--dim-modal` zet het weer aan |

[Toetsen en kleuren](customizing.md#kleuren) vertelt meer over thema's.

## Taal en richting

| Optie | Wat ze doet |
|---|---|
| `--language CODE` | De taal van opschriften en meldingen, zoals `lv`, `ru`, `ja` of `en`. Zonder deze optie wordt de *Taal* uit de instellingen gebruikt, en anders `$LANG` |
| `--direction auto` | Spiegelt het scherm wanneer de taal van rechts naar links wordt geschreven, zoals Hebreeuws of Arabisch. Zonder de optie wordt de *Tekstrichting* uit de instellingen gebruikt, die zo begint |
| `--direction rtl` | Spiegelt het scherm ongeacht de taal, zodat het van rechts naar links leest |
| `--direction ltr` | Spiegelt het scherm nooit |
| `--bidi app` | Navigator zet tekst die van rechts naar links loopt zelf op zijn plaats voordat hij die verstuurt. Zonder de optie wordt de terminal herkend en de juiste manier gekozen |
| `--bidi words` | Elk woord dat van rechts naar links loopt, wordt omgekeerd verstuurd, voor een terminal zoals kitty die het weer omdraait |

Dezelfde keuzes staan op de pagina [Interface](settings.md#interface) van de instellingen.

## Als er iets misgaat

| Optie | Wat ze doet |
|---|---|
| `--on-error dialog` | Een onverwachte fout toont een venster met de details ervan, en u kunt doorgaan |
| `--on-error crash` | Een onverwachte fout sluit Navigator af en drukt de details ervan af |

In beide gevallen wordt de fout toegevoegd aan `errors.log`, naast de database: in `~/.local/state/navigator`, of
in de map die `--database` noemt. De pagina [Systeem](settings.md#systeem) van de instellingen heeft dezelfde keuze.

## Binnen Navigator

Wie `nav` typt op de eigen opdrachtregel van Navigator, start geen tweede kopie: er wordt gemeld dat Navigator al
draait en dat `Ctrl+O` ernaar terugkeert.
