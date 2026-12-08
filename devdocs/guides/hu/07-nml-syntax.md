<!-- source: a4f4642c6a46 -->
# A `.nml` nyelv

Egy `.nml` dokumentum egyetlen widgetosztályt deklarál: a tulajdonságait, a gyermekeit és azok elhelyezését, valamint
az eseményekre adott egysoros válaszokat. A build Pythonná alakítja (lásd [Komponensek](08-components.md)). A
szintaxis behúzásalapú, mint a Kivyé; a modell a QML-é: widgetek fája, amelyek tulajdonságértékei naprakészen maradó
kifejezések.

## Egy teljes dokumentum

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

Fentről lefelé: Python-importok, egy `#:` dokumentációs megjegyzés, a gyökérblokk, amely megnevezi az osztályt és az
alaposztályát, egy deklarált tulajdonság, három sor, amely az alaposztály által deklarált tulajdonságokat állítja,
majd három gyermek, mindegyik saját blokkban.

## Lexikai szabályok

- A blokkokat behúzás hozza létre, szóközökkel. A tabulátor hiba.
- Az a sor, amely `:` jellel végződik, és utána nincs semmi, blokkot nyit.
- Egy logikai sor csak addig folytatódik, amíg egy zárójel nyitva van, ahogy Pythonban.
- A `#` csak akkor kezd megjegyzést, ha szóköz, a sor vége vagy `:` követi, így a `style:` blokkban a `#1e1e2e`
  szín.
- A közvetlenül egy deklaráció, egy tulajdonságsor vagy egy gyermek fölötti `#:` sorok annak dokumentációját adják. A
  generátor bemásolja őket az általa írt Python-kódba.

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

## Importok és a gyökérblokk

A dokumentum hagyományos Python `from ... import ...` sorokkal nevezi meg a típusait, amelyek szó szerint kerülnek át
a generált modulba. Az `import *` és a `from __future__` elutasításra kerül.

A gyökérblokk feje nevezi meg az osztályt. A `Name(Base):` egy importált osztályból származik; a puszta `Name:` a
[`Widget`](../../reference/navkit/widget.md#widget) osztályból.

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- A gyökérblokk nem kap `id` értéket: minden kifejezésben `root` a neve.
- Írja puszta `Banner:` alakban, soha ne `Banner(Widget):` alakban; a megnevezett alaposztályt importálni kell.
- Egy gyermek típusának argumentumok nélkül is példányosíthatónak kell lennie: a gyermekblokk `Type(parent=self)`
  hívássá fordul.

## Gyermekek és azonosítók

Egy blokkon belüli, nagybetűvel kezdődő fej gyermekwidget. Az `id` a gyökér attribútumává teszi, amely a dokumentum
minden kifejezéséből és a Python-félből is elérhető.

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

- Az azonosító a dokumentumon belül egyedi, és nem takarhatja el a gyökér egy tulajdonságát (a `name` a
  `Widget.name`, ezért elutasításra kerül).
- Pythonban a gyermek `prompt.query`.

## Tulajdonságsorok

A `name: expression` egy tulajdonságot állít be. Az a kifejezés, amely bármi reaktívat olvas, **kötéssé** válik:
újra kiértékelődik, valahányszor megváltozik, amit olvasott.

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

A kifejezésben szereplő nevek ebben a sorrendben oldódnak fel:

| Név | Jelentése |
|---|---|
| `self` | az a widget, amelyen a sor áll |
| `parent` | a widget szülője |
| `root` | a dokumentum által deklarált komponens |
| magának a widgetnek egy tulajdonsága (`width`, `text`) | az a tulajdonság |
| egy `id` | a gyökérnek az a gyermeke |
| bármi más | globális név: egy beépített név vagy egy import |

A puszta név elsősorban a widget saját tulajdonságát jelenti: egy `Label` alatt a `text` a címke felirata, még akkor
is, ha van `id: text`. A gyermek eléréséhez írja `root.text` alakban.

Az a sor, amely semmi reaktívat nem olvas, egyszerű értékadás (`width: 11`). Az a sor, amely egy importált modult
vagy objektumot olvas (`SETTINGS.interface.clock`), kötés lesz, mert az megváltozhat.

## Egyszeri beállítás: `name = expression`

A `:` helyett írt `=` egyszer értékeli ki a kifejezést, a widget felépítésekor, és az eredményt adja értékül. Olyan
tulajdonsághoz használja, amelyet később maga a widget változtat meg (egy panel útvonala, egy ablak téglalapja), amit
egy kötés megtiltana.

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

Egy élő kötésre való értékadás kivételt dob, ezért azt a tulajdonságot, amelyet a navigálás változtat, nem szabad
kötni.

## Deklarációk

Öt direktívasor deklarál valamit a gyökér osztályán. Mind a gyökérblokk sorai.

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

- A `property` értékei kifejezések; a típus az alapértékből következik.
- A `style_property` értékei stíluslap-értékek, nem Python: `auto | none`, `0`, `true`.
- Az `alias` célja `id.attribute`, egyetlen szint mélységben. Az álnéven keresztül hozzárendelt kötés az álnevet
  definiáló widgethez képest értékelődik ki.
- A `class` csak olyan attribútumot nevezhet meg, amely az alaposztályban már megvan, és értéke csak az importokat
  használhatja.
- Az `event Submitted` egy `emits` bejegyzést és egy kezelőnevet ad az osztálynak: `on_submitted`. Azt az
  eseményt, amelyet a Python-fél bocsát ki, Pythonban kell deklarálni, soha nem mindkét helyen.

## Kezelők

Egy widgeten az `on_<event>: statement` egysoros kezelő. Egyetlen argumentuma az `event`; mindig elfogyasztja az
eseményt. Az `await` megengedett.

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

- Egy sor csak olyan eseményt kezelhet, amelyet a widget osztálya kibocsát (a `Button` `ClickEvent` eseményt
  bocsát ki, ezért `on_click`).
- Ami egy utasításnál hosszabb, az a Python-fél metódusa, amelyet a sor meghív.
- Ha egy kezelőből párbeszédablakot indít, adja át a `spawn` hívásnak: `on_click: root.spawn(root.edit_link())`.
  Kezelőn belül soha ne várjon (`await`) egy párbeszédablakra.

Minden `id` értékkel rendelkező gyermek kap egy `on_<id>_<event>` metódust is minden eseményhez, amelyet az osztálya
kibocsát. A generált változat nem csinál semmit; írja felül a Python-félben:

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

Az adott gyermeken egy kifejezett `on_click:` sor felváltja az `on_browse_click` útvonalat.

## A gyermek beágyazott alakja

Egy gyermek feje kulcsszavas argumentumként is hordozhatja a tulajdonságait. Mindegyik azzá a tulajdonságsorrá válik,
amelyet képvisel, így az eredmény ugyanaz, mint a blokkos alaké. Utána még következhet törzs.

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

A fejben nem megengedett: `id=`, `on_*=` és a blokkok (`style`, `keys`, `anchors`, `when`). A gyökérblokknak nincs
beágyazott alakja.

## `style:`

Bármely widgeten a `style:` blokk egy stíluslap-deklarációkészlet, amely csak arra a widgetre vonatkozik. Build
időben ellenőrzésre kerül; a `$variables` a program futásakor oldódnak fel. Lásd [Stíluslapok](06-stylesheets.md).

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

Csak a gyökéren: a komponens billentyűtáblája, billentyűleírásból parancsba.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

A `ctrl+k z` akkord: két egymás utáni billentyű. Lásd [Események, parancsok és billentyűk](05-events-commands-keys.md).

## `commands:`

Csak a gyökéren: a komponens által kezelt parancsok, mindegyik egy utasítással. Egy parancs alatti `enabled:` és
`checked:` sor megmondja, mikor futhat, és hogy a menü kipipálja-e.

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

Minden sor arra a metódusra fordul, amelyhez a parancs megérkezik (`on_zoom_window`, `on_clear`). Az a kezelő,
amelynek egynél több utasítás kell, vagy el kell utasítania a parancsot, Pythonban marad.

## `anchors:`

Hol helyezkedik el egy widget, élekkel kifejezve. A build `x`/`y`/`width`/`height` kötésekké alakítja őket.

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

| Kulcs | Jelentése |
|---|---|
| `left`, `top` | távolság a szülő kezdő élétől |
| `right`, `bottom` | távolság a szülő záró élétől; önmagában a widget megtartja a méretét |
| `after: id + gap`, `below: id + gap` | ennyivel egy testvér záró éle után |
| `before: id + gap`, `above: id + gap` | ennyivel egy testvér kezdő éle előtt |
| egy kezdő és egy záró él ugyanazon a tengelyen | kifeszítés a kettő között |
| `fill: N` | mind a négy távolság |
| `center: horizontal`, `vertical`, `both` | középre igazítva a szülőben |

Egy horgonyzott oldalt nem lehet tulajdonságsorként is megadni. Egy elrendezés gyermekeit az elrendezés helyezi el, és
nem kapnak horgonyokat.

## `when` blokkok

A `when CONDITION:` olyan tulajdonságsorokat (és legfeljebb egy `anchors:` blokkot) tartalmaz, amelyek a widget saját
sorait helyettesítik, amíg a feltétel teljesül. Minden sort, amelyet helyettesít, rajta kívül is meg kell adni.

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

Több `when` blokk esetén az első nyer, amelynek feltétele teljesül.

## Fenntartott nevek

- A `self`, `root`, `parent` és `event` minden kifejezésben jelent valamit; egyetlen azonosító, tulajdonság vagy
  import sem viselheti ezeket a neveket.
- A `when` kulcsszó; egyetlen tulajdonság vagy azonosító sem nevezhető így.
- Minden, amit a generátor saját magának ír, `_` jellel kezdődik, így minden más név szabad.

## A feliratok le vannak fordítva

A `text`, `title`, `label_text`, `items` vagy `prompt` tulajdonságnak adott sztringliterál automatikusan
lefordításra kerül, és követi a nyelv váltását. Más tulajdonságok sztringjei (`key:`, `history_id:`) nevek, és úgy
maradnak, ahogy írták őket. Lásd [Fordítás és jobbról balra írt szöveg](13-i18n.md).
