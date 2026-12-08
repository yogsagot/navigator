<!-- source: a4f4642c6a46 -->
# Sproget `.nml`

Et `.nml`-dokument erklærer én widgetklasse: dens egenskaber, dens børn og hvordan de placeres, samt reaktioner på
hændelser på én linje. Bygningen gør det til Python (se [Komponenter](08-components.md)). Syntaksen er baseret på
indrykning som Kivys; modellen er QML's: et træ af widgets, hvis egenskabsværdier er udtryk, der holdes ajour.

## Et helt dokument

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

Fra top til bund: Python-importer, en `#:`-dokumentationskommentar, rodblokken, der navngiver klassen og dens base, en
erklæret egenskab, tre linjer, der sætter egenskaber, som basen erklærer, og så tre børn, hver i sin egen blok.

## Leksikalske regler

- Blokke dannes ved indrykning med mellemrum. Et tabulatortegn er en fejl.
- En linje, der ender med `:` uden noget efter, åbner en blok.
- En logisk linje fortsætter kun, mens en parentes er åben, som i Python.
- `#` indleder kun en kommentar, når et mellemrum, linjens slutning eller `:` følger efter, så `#1e1e2e` i en
  `style:`-blok er en farve.
- `#:`-linjer direkte over en erklæring, en egenskabslinje eller et barn er dens dokumentation. Generatoren kopierer
  dem ind i den Python, den skriver.

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## Importer og rodblokken

Et dokument navngiver sine typer med almindelige Python-linjer `from ... import ...`, som kopieres ordret ind i det
genererede modul. `import *` og `from __future__` afvises.

Rodblokkens hoved navngiver klassen. `Name(Base):` arver fra en importeret klasse; et bart `Name:` arver fra
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Rodblokken tager intet `id`: den er `root` i ethvert udtryk.
- Skriv et bart `Banner:`, aldrig `Banner(Widget):`; en navngiven base skal være importeret.
- Et barns type skal kunne konstrueres uden argumenter: en barneblok kompileres til `Type(parent=self)`.

## Børn og id'er

Et hoved med stort begyndelsesbogstav inde i en blok er en barnewidget. Et `id` gør den til en attribut på roden, som
kan nås fra ethvert udtryk i dokumentet og fra Python-halvdelen.

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- Et id er unikt i dokumentet og må ikke skygge for en egenskab på roden (`name` er `Widget.name`, så det afvises).
- I Python er barnet `prompt.query`.

## Egenskabslinjer

`name: expression` sætter en egenskab. Et udtryk, der læser noget reaktivt, bliver en **binding**: det evalueres
igen, hver gang det, det læste, ændrer sig.

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

Navne i et udtryk opløses i denne rækkefølge:

| Navn | Betyder |
|---|---|
| `self` | den widget, linjen står på |
| `parent` | den widgets forælder |
| `root` | den komponent, dokumentet erklærer |
| en egenskab på widgetten selv (`width`, `text`) | den egenskab |
| et `id` | det barn af roden |
| alt andet | et globalt navn: en indbygget funktion eller en import |

Et bart navn betyder først widgettens egen egenskab: under en `Label` er `text` etikettens tekst, selv om der findes
et `id: text`. Skriv `root.text` for at nå barnet.

En linje, der intet reaktivt læser, er en almindelig tildeling (`width: 11`). En linje, der læser et importeret modul
eller objekt (`SETTINGS.interface.clock`), bindes, da det kan ændre sig.

## Sæt én gang: `name = expression`

`=` i stedet for `:` evaluerer udtrykket én gang, mens widgetten bygges, og tildeler resultatet. Brug det til en
egenskab, som widgetten selv ændrer senere (et panels sti, et vindues rektangel), og som en binding ville forbyde.

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

At tildele hen over en levende binding rejser en undtagelse, så alt, der navigerer i en egenskab, må ikke binde den.

## Erklæringer

Fem direktivlinjer erklærer ting på rodens klasse. De er alle linjer i rodblokken.

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- Værdierne for `property` er udtryk; typen udledes af standardværdien.
- Værdierne for `style_property` er stylesheet-værdier, ikke Python: `auto | none`, `0`, `true`.
- Målene for `alias` er `id.attribute`, ét niveau dybt. En binding, der tildeles gennem et alias, evalueres i forhold
  til den widget, der har aliaset.
- `class` skal navngive en attribut, som basen allerede har, og dens værdi må kun bruge importerne.
- `event Submitted` giver klassen en post i `emits` og et handlernavn, `on_submitted`. En hændelse, som
  Python-halvdelen udsender, erklæres i stedet i Python, aldrig begge steder.

## Handlers

`on_<event>: statement` på en widget er en handler på én linje. Dens eneste argument er `event`; den forbruger altid
hændelsen. `await` er tilladt.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- En linje må kun håndtere en hændelse, som widgettens klasse udsender (`Button` udsender `ClickEvent`, altså
  `on_click`).
- Alt, der er længere end én sætning, er en metode i Python-halvdelen, som linjen kalder.
- For at starte en dialogboks fra en handler skal du give den til `spawn`: `on_click: root.spawn(root.edit_link())`.
  Vent aldrig på en dialogboks inde i en handler.

Hvert barn med et `id` får også en metode `on_<id>_<event>` for hver hændelse, dets klasse udsender. Den genererede
gør ingenting; overskriv den i Python-halvdelen:

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

En eksplicit `on_click:`-linje på det barn erstatter ruten via `on_browse_click`.

## Barnets inline-form

Et barns hoved kan bære dets egenskaber som nøgleordsargumenter. Hvert af dem bliver til den egenskabslinje, det står
for, så resultatet er det samme som blokformen. En krop kan stadig følge.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

Ikke tilladt i hovedet: `id=`, `on_*=` og blokkene (`style`, `keys`, `anchors`, `when`). Rodblokken har ingen
inline-form.

## `style:`

En `style:`-blok på en hvilken som helst widget er et sæt stylesheet-erklæringer for netop den widget. Den kontrolleres
ved bygningen; `$variables` opløses, når programmet kører. Se [Stylesheets](06-stylesheets.md).

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

Kun på roden: komponentens tastetabel, fra tastespecifikation til kommando.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` er en akkord: to taster efter hinanden. Se [Hændelser, kommandoer og taster](05-events-commands-keys.md).

## `commands:`

Kun på roden: de kommandoer, denne komponent håndterer, én sætning hver. Linjerne `enabled:` og `checked:` under en
kommando siger, hvornår den kan udføres, og om en menu sætter flueben ved den.

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

Hver linje kompileres til den metode, kommandoen leveres til (`on_zoom_window`, `on_clear`). En handler, der har brug
for mere end én sætning eller skal kunne afslå kommandoen, bliver i Python.

## `anchors:`

Hvor en widget sidder, udtrykt som kanter. Bygningen gør dem til bindinger af `x`/`y`/`width`/`height`.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| Nøgle | Betyder |
|---|---|
| `left`, `top` | indrykning fra forælderens startkant |
| `right`, `bottom` | indrykning fra forælderens slutkant; alene beholder widgetten sin størrelse |
| `after: id + gap`, `below: id + gap` | så langt forbi en søskendes slutkant |
| `before: id + gap`, `above: id + gap` | så langt før en søskendes startkant |
| en start og en slutning på samme akse | stræk mellem dem |
| `fill: N` | alle fire indrykninger |
| `center: horizontal`, `vertical`, `both` | centreret i forælderen |

En forankret side kan ikke også skrives som en egenskabslinje. Børn af et layout placeres af layoutet og tager ingen
ankre.

## `when`-blokke

`when CONDITION:` rummer egenskabslinjer (og højst én `anchors:`-blok), der erstatter widgettens egne, så længe
betingelsen gælder. Hver linje, den erstatter, skal også være skrevet uden for den.

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

Ved flere `when`-blokke vinder den første, hvis betingelse gælder.

## Reserverede navne

- `self`, `root`, `parent` og `event` betyder noget i ethvert udtryk; intet id, ingen egenskab og ingen import må
  bruge dem.
- `when` er et nøgleord; ingen egenskab og intet id må hedde sådan.
- Alt, hvad generatoren skriver til sig selv, begynder med `_`, så ethvert andet navn er frit.

## Tekster oversættes

En strengliteral, der gives til `text`, `title`, `label_text`, `items` eller `prompt`, oversættes automatisk og følger
et sprogskift. Andre egenskabers strenge (`key:`, `history_id:`) er navne og forbliver, som de er skrevet. Se
[Oversættelse og tekst fra højre mod venstre](13-i18n.md).
