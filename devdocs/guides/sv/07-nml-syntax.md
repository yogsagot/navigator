<!-- source: a4f4642c6a46 -->
# Språket `.nml`

Ett `.nml`-dokument deklarerar en widgetklass: dess egenskaper, dess barn och hur de placeras, samt enradiga
reaktioner på händelser. Bygget gör om det till Python (se [Komponenter](08-components.md)). Syntaxen bygger på
indrag, som Kivys; modellen är QML:s: ett träd av widgetar vars egenskapsvärden är uttryck som hålls aktuella.

## Ett helt dokument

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

Uppifrån och ned: Python-importer, en `#:`-dokumentationskommentar, rotblocket som namnger klassen och dess bas, en
deklarerad egenskap, tre rader som sätter egenskaper som basen deklarerar, och sedan tre barn, vart och ett ett eget
block.

## Lexikala regler

- Block skapas med indrag, med mellanslag. Ett tabbtecken är ett fel.
- En rad som slutar med `:` utan något efter öppnar ett block.
- En logisk rad fortsätter bara medan en parentes är öppen, som i Python.
- `#` inleder en kommentar bara när den följs av ett mellanslag, radslutet eller `:`, så `#1e1e2e` i ett
  `style:`-block är en färg.
- `#:`-rader direkt ovanför en deklaration, en egenskapsrad eller ett barn är dess dokumentation. Generatorn kopierar
  dem till den Python-kod den skriver.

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

## Importer och rotblocket

Ett dokument namnger sina typer med vanliga Python-rader `from ... import ...`, som kopieras ordagrant till den
genererade modulen. `import *` och `from __future__` avvisas.

Rotblockets huvud namnger klassen. `Name(Base):` ärver från en importerad klass; ett ensamt `Name:` ärver från
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Rotblocket tar inget `id`: det är `root` i varje uttryck.
- Skriv ett ensamt `Banner:`, aldrig `Banner(Widget):`; en namngiven bas måste importeras.
- Ett barns typ måste gå att konstruera utan argument: ett barnblock kompileras till `Type(parent=self)`.

## Barn och id

Ett huvud med stor begynnelsebokstav inuti ett block är en barnwidget. Ett `id` gör den till ett attribut på roten,
nåbart från varje uttryck i dokumentet och från Python-halvan.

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

- Ett id är unikt i dokumentet och får inte skugga en egenskap på roten (`name` är `Widget.name`, så det avvisas).
- I Python är barnet `prompt.query`.

## Egenskapsrader

`name: expression` sätter en egenskap. Ett uttryck som läser något reaktivt blir en **bindning**: det beräknas igen
varje gång det som det läste ändras.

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

Namn i ett uttryck slås upp i denna ordning:

| Namn | Betyder |
|---|---|
| `self` | den widget som raden står på |
| `parent` | den widgetens förälder |
| `root` | den komponent som dokumentet deklarerar |
| en egenskap på widgeten själv (`width`, `text`) | den egenskapen |
| ett `id` | det barnet till roten |
| allt annat | ett globalt namn: en inbyggd funktion eller en import |

Ett ensamt namn betyder i första hand widgetens egen egenskap: under en `Label` är `text` etikettens text även om det
finns ett `id: text`. Skriv `root.text` för att nå barnet.

En rad som inte läser något reaktivt är en vanlig tilldelning (`width: 11`). En rad som läser en importerad modul
eller ett importerat objekt (`SETTINGS.interface.clock`) binds, eftersom det kan ändras.

## Sätt en gång: `name = expression`

`=` i stället för `:` beräknar uttrycket en gång, medan widgeten byggs, och tilldelar resultatet. Använd det för en
egenskap som widgeten själv ändrar senare (en panels sökväg, ett fönsters rektangel), vilket en bindning skulle
förbjuda.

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

Att tilldela över en levande bindning kastar ett undantag, så allt som navigerar en egenskap får inte binda den.

## Deklarationer

Fem direktivrader deklarerar saker på rotens klass. Alla är rader i rotblocket.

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

- Värdena för `property` är uttryck; typen härleds ur standardvärdet.
- Värdena för `style_property` är formatmallsvärden, inte Python: `auto | none`, `0`, `true`.
- Målen för `alias` är `id.attribute`, en nivå djupt. En bindning som tilldelas genom ett alias beräknas mot den
  widget som har aliaset.
- `class` måste namnge ett attribut som basen redan har, och dess värde får bara använda importerna.
- `event Submitted` ger klassen en post i `emits` och ett hanterarnamn, `on_submitted`. En händelse som Python-halvan
  skickar deklareras i Python i stället, aldrig på båda ställena.

## Hanterare

`on_<event>: statement` på en widget är en enradig hanterare. Dess enda argument är `event`; den konsumerar alltid
händelsen. `await` är tillåtet.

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

- En rad får bara hantera en händelse som widgetens klass skickar (`Button` skickar `ClickEvent`, alltså
  `on_click`).
- Allt som är längre än en sats är en metod i Python-halvan, som raden anropar.
- För att starta en dialogruta från en hanterare, lämna den till `spawn`: `on_click: root.spawn(root.edit_link())`.
  Vänta aldrig på en dialogruta med await inuti en hanterare.

Varje barn med ett `id` får också en metod `on_<id>_<event>` för varje händelse som dess klass skickar. Den
genererade gör ingenting; åsidosätt den i Python-halvan:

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

En uttrycklig `on_click:`-rad på det barnet ersätter vägen via `on_browse_click`.

## Barnets radform

Ett barns huvud kan bära dess egenskaper som nyckelordsargument. Vart och ett blir den egenskapsrad det står för, så
resultatet är detsamma som med blockformen. En kropp kan ändå följa.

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

Inte tillåtet i huvudet: `id=`, `on_*=` och blocken (`style`, `keys`, `anchors`, `when`). Rotblocket har ingen
radform.

## `style:`

Ett `style:`-block på vilken widget som helst är en uppsättning formatmallsdeklarationer för just den widgeten. Det
kontrolleras när bygget körs; `$variables` löses upp när programmet körs. Se [Formatmallar](06-stylesheets.md).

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

Bara på roten: komponentens tangenttabell, från tangentbeskrivning till kommando.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` är ett ackord: två tangenter i tur och ordning. Se
[Händelser, kommandon och tangenter](05-events-commands-keys.md).

## `commands:`

Bara på roten: de kommandon som komponenten hanterar, en sats vardera. Rader med `enabled:` och `checked:` under ett
kommando säger när det kan köras och om en meny sätter en bock vid det.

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

Varje rad kompileras till den metod som kommandot levereras till (`on_zoom_window`, `on_clear`). En hanterare som
behöver mer än en sats, eller måste avböja kommandot, stannar i Python.

## `anchors:`

Var en widget sitter, uttryckt som kanter. Bygget gör om dem till bindningar för `x`/`y`/`width`/`height`.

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

| Nyckel | Betyder |
|---|---|
| `left`, `top` | indrag från förälderns startkant |
| `right`, `bottom` | indrag från förälderns slutkant; ensam behåller widgeten sin storlek |
| `after: id + gap`, `below: id + gap` | så långt bortom ett syskons slutkant |
| `before: id + gap`, `above: id + gap` | så långt före ett syskons startkant |
| en start och ett slut på samma axel | sträck ut mellan dem |
| `fill: N` | alla fyra indragen |
| `center: horizontal`, `vertical`, `both` | centrerad i föräldern |

En förankrad sida kan inte också skrivas som en egenskapsrad. Barn till en layout placeras av layouten och tar inga
ankare.

## `when`-block

`when CONDITION:` innehåller egenskapsrader (och högst ett `anchors:`-block) som ersätter widgetens egna medan
villkoret gäller. Varje rad som det ersätter måste också skrivas utanför det.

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

Flera `when`-block: det första vars villkor gäller vinner.

## Reserverade namn

- `self`, `root`, `parent` och `event` betyder något i varje uttryck; inget id, ingen egenskap och ingen import får
  heta så.
- `when` är ett nyckelord; ingen egenskap eller id får heta så.
- Allt som generatorn skriver för egen räkning börjar med `_`, så alla andra namn är lediga.

## Texter översätts

En strängliteral som ges till `text`, `title`, `label_text`, `items` eller `prompt` översätts automatiskt och följer
med när språket byts. Strängar för andra egenskaper (`key:`, `history_id:`) är namn och står kvar som de är skrivna.
Se [Översättning och text från höger till vänster](13-i18n.md).
