<!-- source: a4f4642c6a46 -->
# De taal `.nml`

Een `.nml`-document declareert één widgetklasse: haar eigenschappen, haar kinderen en hoe die geplaatst worden, en
reacties van één regel op events. De build maakt er Python van (zie [Componenten](08-components.md)). De syntaxis is
gebaseerd op inspringing, zoals die van Kivy; het model is dat van QML: een boom van widgets waarvan de
eigenschapswaarden expressies zijn die actueel blijven.

## Een volledig document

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

Van boven naar beneden: Python-imports, een `#:`-documentatiecommentaar, het rootblok dat de klasse en haar basis
noemt, een gedeclareerde eigenschap, drie regels die eigenschappen instellen die de basis declareert, en dan drie
kinderen, elk met een eigen blok.

## Lexicale regels

- Blokken ontstaan door inspringing, met spaties. Een tab is een fout.
- Een regel die eindigt op `:` zonder iets erna opent een blok.
- Een logische regel loopt alleen door zolang er een haakje open staat, zoals in Python.
- `#` begint alleen een commentaar wanneer er een spatie, het einde van de regel of `:` op volgt, dus `#1e1e2e` in een
  `style:`-blok is een kleur.
- `#:`-regels direct boven een declaratie, een eigenschapsregel of een kind zijn de documentatie ervan. De generator
  kopieert ze naar de Python die hij schrijft.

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

## Imports en het rootblok

Een document noemt zijn typen met gewone Python-regels `from ... import ...`, die letterlijk naar de gegenereerde
module worden gekopieerd. `import *` en `from __future__` worden geweigerd.

De kop van het rootblok noemt de klasse. `Name(Base):` leidt af van een geïmporteerde klasse; een kale `Name:` leidt
af van [`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Het rootblok krijgt geen `id`: het is `root` in elke expressie.
- Schrijf een kale `Banner:`, nooit `Banner(Widget):`; een genoemde basis moet geïmporteerd zijn.
- Het type van een kind moet zonder argumenten te construeren zijn: een kindblok wordt gecompileerd tot
  `Type(parent=self)`.

## Kinderen en id's

Een kop met een hoofdletter binnen een blok is een kindwidget. Een `id` maakt er een attribuut van de root van,
bereikbaar vanuit elke expressie in het document en vanuit de Python-helft.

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

- Een id is uniek in het document en mag geen eigenschap van de root overschaduwen (`name` is `Widget.name`, dus dat
  wordt geweigerd).
- In Python is het kind `prompt.query`.

## Eigenschapsregels

`name: expression` stelt een eigenschap in. Een expressie die iets reactiefs leest, wordt een **binding**: ze wordt
opnieuw geëvalueerd telkens wanneer wat ze las verandert.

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

Namen in een expressie worden in deze volgorde opgezocht:

| Naam | Betekent |
|---|---|
| `self` | de widget waarop de regel staat |
| `parent` | de ouder van die widget |
| `root` | de component die het document declareert |
| een eigenschap van de widget zelf (`width`, `text`) | die eigenschap |
| een `id` | dat kind van de root |
| al het andere | een globale naam: een builtin of een import |

Een kale naam betekent eerst de eigen eigenschap van de widget: onder een `Label` is `text` het opschrift van het
label, ook als er een `id: text` bestaat. Schrijf `root.text` om het kind te bereiken.

Een regel die niets reactiefs leest, is een gewone toewijzing (`width: 11`). Een regel die een geïmporteerde module of
een geïmporteerd object leest (`SETTINGS.interface.clock`), wordt gebonden, omdat dat kan veranderen.

## Eén keer instellen: `name = expression`

`=` in plaats van `:` evalueert de expressie één keer, terwijl de widget wordt gebouwd, en wijst het resultaat toe.
Gebruik dit voor een eigenschap die de widget later zelf verandert (het pad van een paneel, de rechthoek van een
venster), wat een binding zou verbieden.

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

Toewijzen over een actieve binding werpt een exceptie op, dus alles wat een eigenschap navigeert, mag haar niet
binden.

## Declaraties

Vijf directiefregels declareren dingen op de klasse van de root. Het zijn allemaal regels van het rootblok.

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

- Waarden van `property` zijn expressies; het type wordt afgeleid uit de standaardwaarde.
- Waarden van `style_property` zijn stylesheetwaarden, geen Python: `auto | none`, `0`, `true`.
- Doelen van `alias` zijn `id.attribute`, één niveau diep. Een binding die via een alias wordt toegewezen, wordt
  geëvalueerd tegen de widget die de alias heeft.
- `class` moet een attribuut noemen dat de basis al heeft, en de waarde mag alleen de imports gebruiken.
- `event Submitted` geeft de klasse een item in `emits` en een handlernaam, `on_submitted`. Een event dat de
  Python-helft uitzendt, wordt in plaats daarvan in Python gedeclareerd, nooit op beide plaatsen.

## Handlers

`on_<event>: statement` op een widget is een handler van één regel. Zijn enige argument is `event`; hij verbruikt het
event altijd. `await` is toegestaan.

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

- Een regel mag alleen een event afhandelen dat de klasse van de widget uitzendt (`Button` zendt `ClickEvent` uit,
  dus `on_click`).
- Alles wat langer is dan één statement, is een methode in de Python-helft, die de regel aanroept.
- Om vanuit een handler een dialoogvenster te starten, geeft u het aan `spawn`:
  `on_click: root.spawn(root.edit_link())`. Wacht nooit met await op een dialoogvenster binnen een handler.

Elk kind met een `id` krijgt ook een methode `on_<id>_<event>` voor elk event dat zijn klasse uitzendt. De
gegenereerde methode doet niets; overschrijf haar in de Python-helft:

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

Een expliciete regel `on_click:` op dat kind vervangt de route via `on_browse_click`.

## De inline vorm van een kind

De kop van een kind kan zijn eigenschappen als keywordargumenten meedragen. Elk ervan wordt de eigenschapsregel
waarvoor het staat, dus het resultaat is hetzelfde als bij de blokvorm. Er mag nog steeds een body volgen.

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

Niet toegestaan in de kop: `id=`, `on_*=` en de blokken (`style`, `keys`, `anchors`, `when`). Het rootblok heeft
geen inline vorm.

## `style:`

Een `style:`-blok op een willekeurige widget is een set stylesheetdeclaraties voor alleen die widget. Het wordt bij
het bouwen gecontroleerd; `$variables` worden opgelost wanneer het programma draait. Zie
[Stylesheets](06-stylesheets.md).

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

Alleen op de root: de toetsentabel van de component, van toetsspecificatie naar opdracht.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` is een akkoord: twee toetsen na elkaar. Zie [Events, opdrachten en toetsen](05-events-commands-keys.md).

## `commands:`

Alleen op de root: de opdrachten die deze component afhandelt, elk met één statement. Regels `enabled:` en `checked:`
onder een opdracht zeggen wanneer die kan worden uitgevoerd en of een menu haar aanvinkt.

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

Elke regel wordt gecompileerd tot de methode waaraan de opdracht wordt afgeleverd (`on_zoom_window`, `on_clear`). Een
handler die meer dan één statement nodig heeft, of de opdracht moet kunnen weigeren, blijft in Python.

## `anchors:`

Waar een widget staat, uitgedrukt in randen. De build maakt er bindingen van `x`/`y`/`width`/`height` van.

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

| Sleutel | Betekent |
|---|---|
| `left`, `top` | afstand vanaf de beginrand van de ouder |
| `right`, `bottom` | afstand vanaf de eindrand van de ouder; alleen gebruikt behoudt de widget zijn grootte |
| `after: id + gap`, `below: id + gap` | zo ver voorbij de eindrand van een broer- of zuswidget |
| `before: id + gap`, `above: id + gap` | zo ver vóór de beginrand van een broer- of zuswidget |
| een begin en een einde op één as | uitrekken ertussen |
| `fill: N` | alle vier de afstanden |
| `center: horizontal`, `vertical`, `both` | gecentreerd in de ouder |

Een verankerde zijde kan niet ook als eigenschapsregel worden geschreven. Kinderen van een lay-out worden door de
lay-out geplaatst en krijgen geen ankers.

## `when`-blokken

`when CONDITION:` bevat eigenschapsregels (en hoogstens één `anchors:`-blok) die de eigen regels van de widget
vervangen zolang de voorwaarde geldt. Elke regel die het vervangt, moet ook daarbuiten geschreven zijn.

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

Meerdere `when`-blokken: het eerste waarvan de voorwaarde geldt, wint.

## Gereserveerde namen

- `self`, `root`, `parent` en `event` betekenen iets in elke expressie; geen id, eigenschap of import mag die namen
  aannemen.
- `when` is een sleutelwoord; geen eigenschap of id mag zo heten.
- Alles wat de generator voor zichzelf schrijft, begint met `_`, dus elke andere naam is vrij.

## Opschriften worden vertaald

Een stringliteral die aan `text`, `title`, `label_text`, `items` of `prompt` wordt gegeven, wordt automatisch
vertaald en volgt een wisseling van taal. Strings van andere eigenschappen (`key:`, `history_id:`) zijn namen en
blijven zoals ze geschreven zijn. Zie [Vertaling en tekst van rechts naar links](13-i18n.md).
