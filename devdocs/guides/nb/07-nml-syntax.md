<!-- source: a4f4642c6a46 -->
# Språket `.nml`

Et `.nml`-dokument deklarerer én widgetklasse: egenskapene, barna og hvordan de plasseres, og enlinjes reaksjoner på
hendelser. Byggingen gjør det om til Python (se [Komponenter](08-components.md)). Syntaksen er basert på innrykk, som
Kivys; modellen er QMLs: et tre av widgeter der egenskapsverdiene er uttrykk som holdes oppdatert.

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

Ovenfra og ned: Python-importer, en `#:`-dokumentasjonskommentar, rotblokken som navngir klassen og baseklassen, en
deklarert egenskap, tre linjer som setter egenskaper baseklassen deklarerer, og så tre barn, hvert en egen blokk.

## Leksikalske regler

- Blokker lages med innrykk, med mellomrom. En tabulator er en feil.
- En linje som slutter med `:` uten noe etter, åpner en blokk.
- En logisk linje fortsetter bare mens en parentes er åpen, som i Python.
- `#` starter en kommentar bare når et mellomrom, linjeslutt eller `:` følger etter, så `#1e1e2e` i en
  `style:`-blokk er en farge.
- `#:`-linjer rett over en deklarasjon, en egenskapslinje eller et barn er dokumentasjonen av den. Generatoren
  kopierer dem inn i Python-koden den skriver.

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

## Importer og rotblokken

Et dokument navngir typene sine med vanlige Python-linjer `from ... import ...`, som kopieres ordrett inn i den
genererte modulen. `import *` og `from __future__` avvises.

Hodet til rotblokken navngir klassen. `Name(Base):` arver fra en importert klasse; en bar `Name:` arver fra
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Rotblokken tar ingen `id`: den er `root` i hvert uttrykk.
- Skriv en bar `Banner:`, aldri `Banner(Widget):`; en navngitt baseklasse må være importert.
- Et barns type må kunne konstrueres uten argumenter: en barneblokk kompileres til `Type(parent=self)`.

## Barn og id-er

Et hode med stor forbokstav inne i en blokk er en barnewidget. En `id` gjør den til et attributt på roten, som kan nås
fra hvert uttrykk i dokumentet og fra Python-halvdelen.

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

- En id er unik i dokumentet og må ikke skygge for en egenskap på roten (`name` er `Widget.name`, så den avvises).
- I Python er barnet `prompt.query`.

## Egenskapslinjer

`name: expression` setter en egenskap. Et uttrykk som leser noe reaktivt, blir en **binding**: det evalueres på nytt
hver gang det det leste, endres.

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

Navn i et uttrykk slås opp i denne rekkefølgen:

| Navn | Betyr |
|---|---|
| `self` | widgeten linjen står på |
| `parent` | forelderen til den widgeten |
| `root` | komponenten dokumentet deklarerer |
| en egenskap på widgeten selv (`width`, `text`) | den egenskapen |
| en `id` | det barnet av roten |
| alt annet | et globalt navn: en innebygd funksjon eller en import |

Et bart navn betyr først widgetens egen egenskap: under en `Label` er `text` etikettens tekst selv om det finnes en
`id: text`. Skriv `root.text` for å nå barnet.

En linje som ikke leser noe reaktivt, er en vanlig tilordning (`width: 11`). En linje som leser en importert modul
eller et importert objekt (`SETTINGS.interface.clock`), bindes, siden det kan endre seg.

## Sett én gang: `name = expression`

`=` i stedet for `:` evaluerer uttrykket én gang, mens widgeten bygges, og tilordner resultatet. Bruk det for en
egenskap som widgeten selv endrer senere (et panels sti, et vindus rektangel), noe en binding ville forby.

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

Å tilordne over en levende binding kaster et unntak, så det som navigerer en egenskap, må ikke binde den.

## Deklarasjoner

Fem direktivlinjer deklarerer ting på rotens klasse. Alle er linjer i rotblokken.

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

- Verdiene til `property` er uttrykk; typen utledes av standardverdien.
- Verdiene til `style_property` er stilarkverdier, ikke Python: `auto | none`, `0`, `true`.
- Målene for `alias` er `id.attribute`, ett nivå dypt. En binding som tilordnes gjennom et alias, evalueres mot
  widgeten som har aliaset.
- `class` må navngi et attributt baseklassen allerede har, og verdien kan bare bruke importene.
- `event Submitted` gir klassen en oppføring i `emits` og et behandlernavn, `on_submitted`. En hendelse som
  Python-halvdelen sender, deklareres i Python i stedet, aldri begge steder.

## Behandlere

`on_<event>: statement` på en widget er en enlinjes behandler. Det ene argumentet er `event`; den bruker alltid opp
hendelsen. `await` er tillatt.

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

- En linje kan bare behandle en hendelse som widgetens klasse sender (`Button` sender `ClickEvent`, altså
  `on_click`).
- Alt som er lengre enn én setning, er en metode i Python-halvdelen, som linjen kaller.
- For å starte en dialogboks fra en behandler, gi den til `spawn`: `on_click: root.spawn(root.edit_link())`. Vent
  aldri med `await` på en dialogboks inne i en behandler.

Hvert barn med en `id` får også en metode `on_<id>_<event>` for hver hendelse klassen dets sender. Den genererte gjør
ingenting; overstyr den i Python-halvdelen:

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

En eksplisitt `on_click:`-linje på det barnet erstatter ruten via `on_browse_click`.

## Den innebygde barneformen

Et barns hode kan bære egenskapene sine som nøkkelordargumenter. Hvert blir egenskapslinjen det står for, så
resultatet er det samme som med blokkformen. En kropp kan likevel følge.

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

Ikke tillatt på hodet: `id=`, `on_*=` og blokkene (`style`, `keys`, `anchors`, `when`). Rotblokken har ingen
innebygd form.

## `style:`

En `style:`-blokk på en hvilken som helst widget er et sett med stilarkdeklarasjoner for den widgeten alene. Den
kontrolleres ved bygging; `$variables` løses opp når programmet kjører. Se [Stilark](06-stylesheets.md).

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

Bare på roten: komponentens tastetabell, fra tastespesifikasjon til kommando.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` er en akkord: to taster etter hverandre. Se [Hendelser, kommandoer og taster](05-events-commands-keys.md).

## `commands:`

Bare på roten: kommandoene denne komponenten behandler, én setning hver. Linjene `enabled:` og `checked:` under en
kommando sier når den kan kjøres, og om en meny setter hake ved den.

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

Hver linje kompileres til metoden kommandoen leveres til (`on_zoom_window`, `on_clear`). En behandler som trenger mer
enn én setning, eller som må avslå kommandoen, blir i Python.

## `anchors:`

Hvor en widget står, uttrykt som kanter. Byggingen gjør dem om til bindinger for `x`/`y`/`width`/`height`.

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

| Nøkkel | Betyr |
|---|---|
| `left`, `top` | innrykk fra forelderens startkant |
| `right`, `bottom` | innrykk fra forelderens sluttkant; alene beholder widgeten størrelsen sin |
| `after: id + gap`, `below: id + gap` | så langt forbi et søskens sluttkant |
| `before: id + gap`, `above: id + gap` | så langt før et søskens startkant |
| en start og en slutt på én akse | strekk mellom dem |
| `fill: N` | alle fire innrykk |
| `center: horizontal`, `vertical`, `both` | sentrert i forelderen |

En forankret side kan ikke også skrives som en egenskapslinje. Barn av et oppsett plasseres av oppsettet og tar ingen
ankre.

## `when`-blokker

`when CONDITION:` inneholder egenskapslinjer (og høyst én `anchors:`-blokk) som erstatter widgetens egne så lenge
betingelsen gjelder. Hver linje den erstatter, må også være skrevet utenfor den.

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

Flere `when`-blokker: den første hvis betingelse gjelder, vinner.

## Reserverte navn

- `self`, `root`, `parent` og `event` betyr noe i hvert uttrykk; ingen id, egenskap eller import kan ta dem.
- `when` er et nøkkelord; ingen egenskap eller id kan hete det.
- Alt generatoren skriver for seg selv, begynner med `_`, så alle andre navn er ledige.

## Tekster oversettes

En strengliteral gitt til `text`, `title`, `label_text`, `items` eller `prompt` oversettes automatisk og følger et
språkbytte. Strenger i andre egenskaper (`key:`, `history_id:`) er navn og blir stående som de er skrevet. Se
[Oversettelse og høyre-til-venstre-tekst](13-i18n.md).
