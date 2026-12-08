<!-- source: a4f4642c6a46 -->
# Die Sprache `.nml`

Ein `.nml`-Dokument deklariert eine Widget-Klasse: ihre Eigenschaften, ihre Kinder und deren Platzierung sowie
einzeilige Reaktionen auf Ereignisse. Der Build macht daraus Python (siehe [Komponenten](08-components.md)). Die
Syntax beruht auf Einrückung, wie die von Kivy; das Modell ist das von QML: ein Baum von Widgets, deren
Eigenschaftswerte Ausdrücke sind, die stets aktuell bleiben.

## Ein vollständiges Dokument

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

Von oben nach unten: Python-Importe, ein `#:`-Dokumentationskommentar, der Wurzelblock, der die Klasse und ihre
Basisklasse nennt, eine deklarierte Eigenschaft, drei Zeilen, die Eigenschaften der Basisklasse setzen, dann drei
Kinder, jedes ein eigener Block.

## Lexikalische Regeln

- Blöcke entstehen durch Einrückung mit Leerzeichen. Ein Tabulator ist ein Fehler.
- Eine Zeile, die auf `:` endet und hinter dem nichts folgt, öffnet einen Block.
- Eine logische Zeile setzt sich nur fort, solange eine Klammer offen ist, wie in Python.
- `#` beginnt nur dann einen Kommentar, wenn ein Leerzeichen, das Zeilenende oder `:` folgt; `#1e1e2e` in einem
  `style:`-Block ist also eine Farbe.
- `#:`-Zeilen direkt über einer Deklaration, einer Eigenschaftszeile oder einem Kind sind deren Dokumentation. Der
  Generator übernimmt sie in das Python, das er schreibt.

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

## Importe und der Wurzelblock

Ein Dokument benennt seine Typen mit gewöhnlichen Python-Zeilen `from ... import ...`, die unverändert in das
generierte Modul übernommen werden. `import *` und `from __future__` werden abgewiesen.

Der Kopf des Wurzelblocks nennt die Klasse. `Name(Base):` leitet von einer importierten Klasse ab; ein bloßes `Name:`
leitet von [`Widget`](../../reference/navkit/widget.md#widget) ab.

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Der Wurzelblock hat keine `id`: In jedem Ausdruck ist er `root`.
- Schreiben Sie ein bloßes `Banner:`, nie `Banner(Widget):`; eine genannte Basisklasse muss importiert sein.
- Der Typ eines Kindes muss sich ohne Argumente erzeugen lassen: Ein Kind-Block wird zu `Type(parent=self)`
  kompiliert.

## Kinder und ids

Ein großgeschriebener Kopf innerhalb eines Blocks ist ein Kind-Widget. Eine `id` macht es zu einem Attribut der
Wurzel, erreichbar aus jedem Ausdruck im Dokument und aus der Python-Hälfte.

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

- Eine id ist im Dokument eindeutig und darf keine Eigenschaft der Wurzel verdecken (`name` ist `Widget.name` und
  wird deshalb abgewiesen).
- In Python ist das Kind `prompt.query`.

## Eigenschaftszeilen

`name: expression` setzt eine Eigenschaft. Ein Ausdruck, der irgendetwas Reaktives liest, wird zu einer **Bindung**:
Er wird erneut ausgewertet, sobald sich etwas ändert, das er gelesen hat.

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

Namen in einem Ausdruck werden in dieser Reihenfolge aufgelöst:

| Name | Bedeutet |
|---|---|
| `self` | das Widget, an dem die Zeile steht |
| `parent` | das Elternelement dieses Widgets |
| `root` | die Komponente, die das Dokument deklariert |
| eine Eigenschaft des Widgets selbst (`width`, `text`) | diese Eigenschaft |
| eine `id` | dieses Kind der Wurzel |
| alles andere | ein globaler Name: ein Builtin oder ein Import |

Ein bloßer Name bedeutet zuerst die eigene Eigenschaft des Widgets: Unter einem `Label` ist `text` die Beschriftung
des Labels, selbst wenn es eine `id: text` gibt. Schreiben Sie `root.text`, um das Kind zu erreichen.

Eine Zeile, die nichts Reaktives liest, ist eine einfache Zuweisung (`width: 11`). Eine Zeile, die ein importiertes
Modul oder Objekt liest (`SETTINGS.interface.clock`), wird gebunden, weil sich das ändern kann.

## Einmal setzen: `name = expression`

`=` statt `:` wertet den Ausdruck einmal aus, während das Widget gebaut wird, und weist das Ergebnis zu. Verwenden Sie
es für eine Eigenschaft, die das Widget später selbst ändert (den Pfad eines Panels, das Rechteck eines Fensters) und
die eine Bindung deshalb verbieten würde.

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

Eine Zuweisung über eine aktive Bindung löst eine Ausnahme aus; was eine Eigenschaft beim Navigieren ändert, darf sie
also nicht binden.

## Deklarationen

Fünf Direktivenzeilen deklarieren etwas an der Klasse der Wurzel. Alle sind Zeilen des Wurzelblocks.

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

- Werte von `property` sind Ausdrücke; der Typ wird aus dem Standardwert abgeleitet.
- Werte von `style_property` sind Stylesheet-Werte, kein Python: `auto | none`, `0`, `true`.
- Ziele von `alias` sind `id.attribute`, eine Ebene tief. Eine über einen Alias zugewiesene Bindung wird gegenüber
  dem Widget ausgewertet, das den Alias hat.
- `class` muss ein Attribut nennen, das die Basisklasse bereits hat, und sein Wert darf nur die Importe verwenden.
- `event Submitted` gibt der Klasse einen Eintrag in `emits` und einen Handler-Namen, `on_submitted`. Ein Ereignis,
  das die Python-Hälfte sendet, wird stattdessen in Python deklariert, nie in beiden.

## Handler

`on_<event>: statement` an einem Widget ist ein einzeiliger Handler. Sein einziges Argument ist `event`; er
verbraucht das Ereignis immer. `await` ist erlaubt.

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

- Eine Zeile darf nur ein Ereignis behandeln, das die Klasse des Widgets sendet (`Button` sendet `ClickEvent`, also
  `on_click`).
- Alles, was länger als eine Anweisung ist, ist eine Methode in der Python-Hälfte, die die Zeile aufruft.
- Um aus einem Handler einen Dialog zu starten, übergeben Sie ihn an `spawn`:
  `on_click: root.spawn(root.edit_link())`. Warten Sie in einem Handler nie mit `await` auf einen Dialog.

Jedes Kind mit einer `id` bekommt außerdem für jedes Ereignis, das seine Klasse sendet, eine Methode
`on_<id>_<event>`. Die generierte tut nichts; überschreiben Sie sie in der Python-Hälfte:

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

Eine ausdrückliche Zeile `on_click:` an diesem Kind ersetzt den Weg über `on_browse_click`.

## Die Inline-Form eines Kindes

Der Kopf eines Kindes kann dessen Eigenschaften als Schlüsselwortargumente tragen. Jedes wird zu der
Eigenschaftszeile, für die es steht, das Ergebnis ist also dasselbe wie in der Blockform. Ein Rumpf darf trotzdem
folgen.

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

Im Kopf nicht erlaubt sind `id=`, `on_*=` und die Blöcke (`style`, `keys`, `anchors`, `when`). Der Wurzelblock hat
keine Inline-Form.

## `style:`

Ein `style:`-Block an einem beliebigen Widget ist ein Satz Stylesheet-Deklarationen nur für dieses Widget. Er wird
beim Build geprüft; `$variables` werden zur Laufzeit aufgelöst. Siehe [Stylesheets](06-stylesheets.md).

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

Nur an der Wurzel: die Tastentabelle der Komponente, Tastenangabe auf Befehl.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` ist eine Tastenfolge (Chord): zwei Tasten nacheinander. Siehe
[Ereignisse, Befehle und Tasten](05-events-commands-keys.md).

## `commands:`

Nur an der Wurzel: die Befehle, die diese Komponente behandelt, je eine Anweisung. Zeilen `enabled:` und `checked:`
unter einem Befehl sagen, wann er ausgeführt werden kann und ob ein Menü ihn mit einem Häkchen versieht.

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

Jede Zeile wird zu der Methode kompiliert, an die der Befehl zugestellt wird (`on_zoom_window`, `on_clear`). Ein
Handler, der mehr als eine Anweisung braucht oder den Befehl ablehnen muss, bleibt in Python.

## `anchors:`

Wo ein Widget sitzt, ausgedrückt über Kanten. Der Build macht daraus Bindungen für `x`/`y`/`width`/`height`.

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

| Schlüssel | Bedeutet |
|---|---|
| `left`, `top` | Abstand von der Anfangskante des Elternelements |
| `right`, `bottom` | Abstand von der Endkante des Elternelements; allein behält das Widget seine Größe |
| `after: id + gap`, `below: id + gap` | so weit hinter der Endkante eines Geschwisters |
| `before: id + gap`, `above: id + gap` | so weit vor der Anfangskante eines Geschwisters |
| ein Anfang und ein Ende auf einer Achse | dazwischen strecken |
| `fill: N` | alle vier Abstände |
| `center: horizontal`, `vertical`, `both` | im Elternelement zentriert |

Eine verankerte Seite kann nicht zusätzlich als Eigenschaftszeile geschrieben werden. Kinder eines Layouts werden vom
Layout platziert und nehmen keine Anker.

## `when`-Blöcke

`when CONDITION:` enthält Eigenschaftszeilen (und höchstens einen `anchors:`-Block), die die eigenen Zeilen des
Widgets ersetzen, solange die Bedingung gilt. Jede Zeile, die er ersetzt, muss auch außerhalb von ihm stehen.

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

Bei mehreren `when`-Blöcken gewinnt der erste, dessen Bedingung gilt.

## Reservierte Namen

- `self`, `root`, `parent` und `event` haben in jedem Ausdruck eine Bedeutung; keine id, Eigenschaft und kein Import
  darf sie verwenden.
- `when` ist ein Schlüsselwort; keine Eigenschaft und keine id darf so heißen.
- Alles, was der Generator für sich selbst schreibt, beginnt mit `_`, jeder andere Name ist also frei.

## Beschriftungen werden übersetzt

Ein Zeichenketten-Literal, das an `text`, `title`, `label_text`, `items` oder `prompt` übergeben wird, wird
automatisch übersetzt und folgt einem Sprachwechsel. Zeichenketten anderer Eigenschaften (`key:`, `history_id:`) sind
Namen und bleiben, wie sie geschrieben sind. Siehe [Übersetzung und Text von rechts nach links](13-i18n.md).
