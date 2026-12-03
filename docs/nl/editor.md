# De editor

`F4` opent het bestand onder de cursor in de editor. Elke opdracht staat ook in het menu *Editor*, dat op de
menubalk staat zolang er een editor open is.

![De editor op een Python-bestand: de tekst in kleur, en de regel, de kolom, het regeleinde en de codering op het onderste kader](shots/editor.svg)

## Toetsen

| Toets | Wat het doet |
|---|---|
| `F2` | Opslaan |
| `Shift+F2` | Opslaan onder een andere naam |
| `Ctrl+F4` | De editor sluiten; vraagt het eerst als de tekst is gewijzigd |
| `Alt+Backspace` | Ongedaan maken |
| `Alt+Shift+Backspace` | Opnieuw uitvoeren |
| `Ctrl+Y` | De regel verwijderen |
| `Ctrl+Backspace` | Het woord links verwijderen |
| `Ctrl+N` | Een regel invoegen |
| `F7`, `Ctrl+F7` | [Zoeken en vervangen](#zoeken-en-vervangen) |
| `Alt+G` | [Naar een regel gaan](#naar-een-regel-gaan) |
| `Alt+PgUp` | De eerder bewerkte bestanden weergeven |

## Een bestand openen

| Toets of item | Wat het opent |
|---|---|
| `F4` | Het bestand onder de cursor |
| `Alt+F4`, `Ctrl+K`, *Bestand > Bewerken > Andere editor* | Het bestand onder de cursor in de andere editor: zie hieronder |
| `Shift+F4`, *Bestand > Bewerken > Nieuw bestand bewerken* | Een bestand dat u opgeeft in een [bestandsvenster](dialogs.md#een-bestand-kiezen). Een naam die nog niet bestaat, wordt aangemaakt wanneer u opslaat |
| *Bestand > Bewerken > Openen* | Een bestand dat u kiest in een bestandsvenster, zonder dat er een bestandsbeheerder nodig is. Een naam die nog niet bestaat, wordt aangemaakt wanneer u opslaat |
| `Alt+PgUp` | Een bestand uit de lijst van eerder bewerkte bestanden |

`F4` gebruikt de editor van Navigator, en *Andere editor* een ander programma: het programma dat `editors.ini` voor
het bestand noemt ([bestandskoppelingen](user-menu.md#bestandskoppelingen)), anders een lijst van de in de terminal
geïnstalleerde editors, zoals `vim` of `nano`, waarbij de gekozen editor in een eigen venster draait. Met *Interne
editor* uitgevinkt op de pagina [Systeem](settings.md#systeem) van de instellingen wisselen de twee toetsen van plaats:
`F4` start het programma van `editors.ini`, anders `$EDITOR`, en *Andere editor* gebruikt de editor van Navigator.
`Ctrl+K` is er omdat veel windowmanagers de terminal sluiten bij `Alt+F4`.

`F4` op een map opent de [bestandskenmerken](file-operations.md#bestandskenmerken) ervan.

Een bestand dat eerder is bewerkt, opent waar u het hebt achtergelaten.

## Blokken en het klembord

Houd `Shift` ingedrukt terwijl u de cursor verplaatst, of sleep met de muis, om een blok te markeren.

| Toets | Wat het doet |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Het blok kopiëren |
| `Shift+Del`, `Ctrl+X` | Het blok knippen |
| `Shift+Ins`, `Ctrl+V` | Plakken |
| `Ctrl+Del` | Het blok verwijderen |
| `Alt+Shift+I`, `Alt+Shift+O` | Het blok laten inspringen en het inspringen terugdraaien |
| `Alt+Shift+U`, `Alt+Shift+L` | Het blok in hoofdletters, in kleine letters zetten |
| `Alt+T` | De regels van het blok sorteren |
| `Alt+H` | Het blok verbergen of tonen |

[Kopiëren en plakken](clipboard.md) legt uit welke van de kopieer- en plaktoetsen in welke terminal werken.

Het submenu *Opties* schakelt het gedrag van dit venster om, zoals automatisch inspringen, regelnummers en
syntaxmarkering. Waarmee een nieuwe editor begint, stelt u in op de pagina [Editor/viewer](settings.md#editorviewer)
van de instellingen.

## Zoeken en vervangen

`F7` zoekt tekst en `Ctrl+F7` vervangt die. `Shift+F7` herhaalt de laatste zoekopdracht, vervanging inbegrepen.

Het venster opent met een gok naar wat u zoekt: de gemarkeerde tekst als die op één regel staat, anders het woord
onder de cursor.

![Het venster Vervangen van de editor: de zoektekst, de nieuwe tekst, opties, richting, bereik en oorsprong](shots/editor-replace.svg)

- *Zoektekst* is de tekst om naar te zoeken. `Down` op de regel opent de geschiedenis van eerdere zoekopdrachten.
- *Nieuw* is bij vervangen wat er in de plaats komt.

### Opties

- *Hoofdlettergevoelig* maakt onderscheid tussen hoofdletters en kleine letters.
- *Alleen hele woorden* slaat een treffer over die deel is van een langer woord.
- *Vragen bij vervangen* vraagt het vóór elke vervanging: *Ja*, *Nee*, *Alle* voor deze en elke volgende, of
  *Annuleren*.

### Waar zoeken

- *Richting*: *Vooruit* naar het einde van de tekst, of *Achteruit* naar het begin ervan.
- *Bereik*: *Globaal* doorzoekt de hele tekst, *Geselecteerde tekst* alleen het gemarkeerde blok.
- *Oorsprong*: *Hele bereik* begint aan het begin van het bereik, *Vanaf cursor* bij de cursor.

### Vervangen

*OK* vervangt de eerste treffer. *Alles vervangen* vervangt ze allemaal, en zegt hoeveel er zijn vervangen. Elke
vervanging kan afzonderlijk ongedaan worden gemaakt.

### De zoekbalk

`Ctrl+F` en `Ctrl+R` openen een balk binnen het editorvenster in plaats van een venster. Die zoekt terwijl u typt,
licht elke treffer op het scherm op, en kan zoeken met een reguliere expressie.

## Naar een regel gaan

![Het venster Naar regel met 120, het laatst getypte getal, in de invoerregel](shots/go-to-line.svg)

`Alt+G` vraagt om een regelnummer en zet de cursor op die regel. Regels worden geteld vanaf 1. Het venster opent met
het getal dat u het laatst hebt getypt.

## Marges

![Het venster Marges instellen: de linkermarge 0, de rechtermarge 72 en het inspringen van de alinea 4](shots/margins.svg)

*Editor > Alinea > Marges* stelt de drie getallen in waartussen het opmaken van alinea's werkt. Ze gelden alleen voor
dit editorvenster; de beginwaarden komen uit de editorinstellingen.

- *Linkermarge* is de kolom waarop elke regel begint.
- *Rechtermarge* is de laatste kolom die een regel mag bereiken.
- *Alinea* is de kolom waarop de eerste regel van een alinea begint.

Om een alinea op te maken, markeert u die als blok en drukt u op `Alt+J` om hem uit te vullen, `Alt+L` om hem tegen
de linkermarge te zetten, `Alt+R` tegen de rechter, of `Alt+C` om hem te centreren. Het hele blok wordt als één
alinea behandeld.

## Syntaxmarkering

De editor en de viewer kleuren de tekst van een programma, een webpagina, een configuratiebestand en vele andere naar
wat elk deel is. Welke kleuring een bestand krijgt, wordt bepaald door de naam ervan, in `highlight.ini`, en voor een
script zonder bekende extensie door de eerste regel, zoals `#!/bin/sh`: *Opties > Highlightbestand bewerken* opent
dat bestand in de editor.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Elke sectie is een [bestandsmasker](panels.md#bestandsmaskers). De eerste sectie die bij het bestand past en een `lexer`
  noemt, kiest de taal; een bestand dat door geen enkele sectie wordt opgepakt, laat raden over aan Pygments.
- `lexer` noemt de taal, zoals Pygments die noemt (`python3 -m pygments -L lexers` geeft ze weer). `none` kleurt
  niets; `auto` laat Pygments raden aan de hand van de naam en de inhoud.
- Een sectie kan ook de opties van de editor voor die bestanden instellen, onder de namen die ze hebben in de sectie
  `[editor]` van `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`,
  `right_margin`, `line_ending` en andere. Elke optie komt uit de eerste passende sectie die haar instelt. De eigen
  opmerkingen van het bestand noemen ze allemaal. Een eerder bewerkt bestand houdt de opties waarmee het is
  achtergelaten.

Voor één venster kiest *Editor > Bestandstype* (`Ctrl+Shift+H`) een andere taal, en zet *Editor > Opties >
Syntaxmarkering* de kleuring uit en aan. De kleuren zijn die van het thema.

## Gesplitst voorbeeld

*Editor > Opties > Gesplitst voorbeeld* (`Ctrl+Shift+P`, of `‖` op het onderste kader) toont een Markdown- of
HTML-bestand weergegeven rechts van de tekst ervan, zoals de [opmaakweergave](viewer.md#wat-bijzonder-wordt-getoond) van
`F3` het toont, en houdt het bij met wat u typt. De weergegeven kant volgt de tekst: de bovenkant ervan is het deel
waarin de eerste regel van de tekst op het scherm staat. Sleep de lijn tussen de twee om een van beide kanten breder
te maken; een dubbelklik verdeelt ze weer gelijk. Het item is grijs voor andere bestanden. Een bestand opent weer met
de splitsing zoals u die hebt achtergelaten.

![De editor op een Markdown-bestand: de tekst links, dezelfde notities rechts weergegeven](shots/editor-preview.svg)

## Taalservers

Een taalserver is een programma dat één taal begrijpt -- Python, C, Rust, Go, TypeScript en andere -- en zegt wat er
mis is met een tekst terwijl die wordt geschreven. Met *Editor > Opties > Taalserver* aan opent de editor de tekst op
de server voor dat soort bestand, stuurt hem wat u typt, en onderstreept wat de server meldt. Met *Regelnummers* aan
toont een teken naast het nummer de regel: een fout, een waarschuwing of een opmerking.

De server kent ook de namen in de tekst: waar elke naam is gedefinieerd, waar hij wordt gebruikt, en wat hij is.

| Toets | Wat het doet |
|---|---|
| `Alt+Down` | Naar het volgende probleem gaan, na het laatste weer naar het eerste; de melding ervan verschijnt even |
| `Alt+Up` | Naar het vorige gaan |
| `F12` | Naar de plek gaan waar de naam bij de cursor is gedefinieerd, en het bestand openen als het een ander is -- in een project, in een tabblad van het projectvenster; meerdere plekken worden in een venster aangeboden |
| `Shift+F12` | Elke plek waar de naam bij de cursor wordt gebruikt, in een venster; kies er een om erheen te gaan |
| `Ctrl+Alt+Left` | Teruggaan naar waar de laatste `F12` of verwijzing vandaan kwam; nogmaals voor de vorige |
| `Ctrl+Shift+I` | Wat de server zegt over de naam bij de cursor -- het type, de documentatie -- ernaast, tot de volgende toets |
| `Ctrl+Space` | De namen die bij de cursor kunnen staan, in een venster eronder; typen vernauwt de lijst, `Enter` zet de gekozen naam in plaats van de begonnen naam. Is er maar één, dan gaat die er meteen in |
| `Ctrl+Shift+Space` | De aanroep waarin de cursor staat: de parameters ervan, met de parameter die wordt getypt apart gezet |
| `Ctrl+Alt+L` | De tekst opmaken zoals de server dat doet: inspringingen, spaties, regeleinden. Met een gemarkeerd blok alleen de regels daarvan, als de server dat kan |
| `Shift+F6` | De naam bij de cursor hernoemen: vraagt om de nieuwe naam en wijzigt hem dan overal waar hij wordt gebruikt |
| `Alt+Enter` | Wat de server hier aanbiedt te doen -- het probleem onder de cursor oplossen, de imports opruimen -- in een venster; kies er een om het uit te voeren |

Wat deze wijzigen, wordt in de editor gewijzigd, nooit rechtstreeks op de schijf: een bestand dat de wijziging
bereikt en niet open is, wordt in een eigen venster geopend, met de tekst gewijzigd en niet opgeslagen, zodat u het
kunt bekijken en opslaan -- of het daar ongedaan maken, één stap per bestand. Een aanvulling die een import nodig
heeft, brengt die ook mee, in dezelfde stap voor ongedaan maken.

Een deel komt vanzelf terwijl u typt: na een `.` opent het venster met namen, en na een `(` verschijnen de
parameters van de aanroep naast de cursor en volgen ze u van de ene naar de volgende terwijl u de komma's typt --
welke tekens dit doen, kiest de server.

Ze staan allemaal in *Editor > Taalserver* en, met een rechterklik in de tekst, in *Taalserver-hulpmiddelen*, met
*Problemen* (`Ctrl+Alt+P`), dat elk probleem in een venster weergeeft om er een uit te kiezen. Als de muis op een
onderstreept woord rust, wordt de melding ervan ook getoond. `Ctrl+Shift+I` en `Ctrl+Shift+Space` bereiken Navigator
alleen in een terminal die het toetsenbordprotocol van kitty spreekt; gebruik elders het menu.

De optie staat uit voor een nieuwe editor; *Taalserver* in *Opties > Configuratie > Editor/viewer* zet haar aan voor
elke editor. Welke server voor welk bestand draait, staat in `lsp.ini`, naast `navigator.ini`, dat *Opties >
Taalserverbestand bewerken* opent:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Elke sectie is een [bestandsmasker](panels.md#bestandsmaskers); de eerste die bij het bestand past, kiest de server.
- `command` is de opdrachtregel van de server. Leeg, of `none`, betekent geen server voor die bestanden.
- `language` is de naam van de taal zoals servers die kennen.
- `roots` noemt de bestanden of mappen die de bovenste map van een project aangeven, gezocht vanaf de map van het
  bestand omhoog. Een server wordt eenmaal per project gestart en gedeeld door elk bestand daarin, en een minuut nadat
  het laatste bestand is gesloten gestopt.

Het bestand noemt de gangbare servers: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` en `jdtls`. Ze maken geen deel uit van Navigator: installeer de servers
die u wilt. Een server die niet is geïnstalleerd, wordt eenmaal gemeld, wanneer een bestand er voor het eerst om
vraagt. Alleen bestanden op de schijf worden op een server geopend; een bestand op een extern station of in een
archief wordt bewerkt zoals voorheen.

## Projecten

![Een project: de boom van de map links, twee bestanden in tabbladen, en de tekst van het tweede](shots/project.svg)

*Bestand > Projecten > Openen* kiest een map uit een [boom](trees.md#van-map-wisselen) en opent die als project: een
editorvenster met de bestanden van de map in een boom links en een tabblad voor elk geopend bestand boven de tekst. De
map kan op de schijf staan of overal waar een paneel bij kan, zoals een SFTP-server, een archief of een container; een
bestand van een ander station wordt opgehaald en teruggezet wanneer u het opslaat, zoals `F4` daar doet.

| Toets of muis | Wat het doet |
|---|---|
| `Enter` of een dubbelklik op een bestand in de boom | Het openen in een tabblad, of het tabblad ervan naar voren halen |
| `Enter` op een map, `+`, `-` | De tak openen of sluiten |
| `Alt+F1` | Wisselen tussen de boom en de tekst |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Het volgende tabblad, het vorige |
| Een klik op een tabblad | Het bestand ervan tonen |
| Een klik op de `×` van een tabblad | Het sluiten; vraagt het eerst als de tekst is gewijzigd |
| Een tabblad slepen | Het langs de strook verplaatsen |
| Een rechterklik op een tabblad | *Sluiten*, *Alles sluiten*, *Overige sluiten* |
| De lijn tussen de boom en de tekst slepen | De boom breder of smaller maken; een dubbelklik zet hem terug |
| `Ctrl+R`, `Ctrl+H` in de boom | De boom opnieuw inlezen; puntbestanden tonen of verbergen |

Elk tabblad houdt zijn eigen cursor, blok, markeringen en ongedaan maken bij, en `F2`, zoeken en het menu *Editor*
werken op het getoonde tabblad. `Ctrl+F2` slaat elk gewijzigd tabblad op. Bij het sluiten van het venster wordt naar
elk gewijzigd bestand op zijn beurt gevraagd.

*Bestand > Projecten > Lijst* geeft de eerder geopende projecten weer, nieuwste eerst, zoals de lijst van eerder
bewerkte bestanden dat doet (`Space` zet er een vast, `Delete` vergeet het). Een project opent weer zoals u het hebt
achtergelaten: de tabbladen, het getoonde tabblad, de plek in elk bestand, de breedte van de boom en de open takken.
De laatste vijf geopende projecten staan ook onderaan het menu *Projecten* zelf, genummerd `1` tot `5`.
