<!-- source: 6b5688c2e2ed -->
# Dialoge und Steuerelemente

Ein Dialog ist ein [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): ein gerahmtes, zentriertes,
modales Feld mit einer Reihe von Schaltflächen und einer Antwort. Diese Seite baut einen Dialog, führt ihn aus und
liest, was er antwortet.

## Ein Dialog im Markup

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: Find files by name.
FindDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Find files"
    help_topic: "find.md"

    Field:
        id: mask
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~M~ask"
        label_width: 8
        history_id: "find_mask"

    CheckBoxes:
        id: options
        y: 4
        height: 2
        anchors:
            left: 2
            right: 2
        items: ["~C~ase sensitive", "~H~idden files"]

    Label:
        x: 2
        y: 7
        width: 12
        text: "~W~here"
        link: where

    RadioButtons:
        id: where
        x: 14
        y: 7
        height: 1
        anchors:
            right: 2
        items: ["~H~ere", "~E~verywhere"]
```

```python
# find_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class FindDialog(Dialog):
    def accept(self) -> Any:
        """What OK answers: the mask, the two options and where to look."""
        return (
            self.mask.value,
            bool(self.options.value & 1),
            bool(self.options.value & 2),
            ("here", "everywhere")[self.where.value],
        )
```

- `modal_width`/`modal_height` bestimmen die Größe des Feldes; die Basisklasse zentriert es.
- Ohne `buttons:`-Zeile zeigt der Dialog OK und Abbrechen, unten.
- Tab durchläuft die Steuerelemente in der Reihenfolge des Baums, die eigenen Schaltflächen des Dialogs zuletzt.
  Alt+Buchstabe erreicht das Steuerelement, dessen Beschriftung diesen Buchstaben mit `~` markiert.

## Steuerelemente

| Steuerelement | Was es enthält |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, umbrochen mit `wrap: True`; erhält nie den Fokus |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | eine Beschriftung, deren `~X~`-Buchstabe ihrem `link` den Fokus gibt |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | eine Zeile Text, `value`; `password: True` zeigt `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | ein `Label`, eine `InputLine` und eine optionale Verlaufsschaltfläche in einer Reihe; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` ist eine Bitmenge, Bit *i* für Eintrag *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` ist der gewählte Index |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; sendet `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` und ein `cursor` |

Einzeilige Steuerelemente (`Label`, `InputLine`, `Field`, `StaticText`) sind standardmäßig eine Zeile hoch; schreiben
Sie bei ihnen kein `height: 1`.

### Verlauf

`history_id` an einem `Field` fügt eine Schaltfläche `▐↓▌` hinzu, die die Zeilen aufklappt, die zuvor in Felder mit
dieser Id eingegeben wurden. OK speichert die Zeile, Abbrechen nicht. Ids sind einfache Zeichenketten, die von allen
Dialogen geteilt werden:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

GotoDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Go to"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory"
        label_width: 11
        history_id: "goto"
```

Eine feste Liste statt eines Verlaufs: Setzen Sie `choices` des Feldes aus Python
(`self.target.choices = ["/", "/tmp"]`).

## Schaltflächen

`buttons:` wählt die Reihe, die der Dialog zeigt:

| `buttons` | Reihe | Antworten |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (Standard) | OK, Abbrechen | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Abbrechen, Hilfe | wie oben |
| `"yes-no"` | Ja, Nein | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Ja, Nein, Abbrechen | `True`, `False`, `None` |
| `"none"` | nichts | was die eigenen Schaltflächen des Dialogs sagen |

Andere Schaltflächen: Schreiben Sie `buttons: "none"`, setzen Sie Ihre eigenen in eine
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) und führen Sie sie in
`buttons_row` auf, damit sie in der Tab-Reihenfolge zuletzt kommen.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.commands import Help
from navml.widgets.dialog.dialog import Dialog

OverwriteQuery(Dialog):
    modal_width: 46
    modal_height: 8
    title: "File exists"
    prompt: "Overwrite the file?"
    buttons: "none"
    buttons_row: (overwrite, skip, cancel_all, helper)

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2

        Button:
            id: overwrite
            text: "~O~verwrite"
            default: True
            on_click: root.close("overwrite")

        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")

        Button:
            id: cancel_all
            text: "Cancel"
            on_click: root.close(None)

        Button:
            id: helper
            text: "Help"
            command: Help
```

- `default: True` ist die Schaltfläche, die Enter drückt, wo auch immer der Fokus ist.
- `command:` lässt die Schaltfläche einen Befehl anfordern, wie es ihre Taste täte, statt einen Klick zu senden.
- `prompt` ist die Meldung über den Schaltflächen; sie wird nur angezeigt, solange sie nicht leer ist.

## Einen Dialog ausführen

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) zeigt den Dialog und gibt
seine Antwort zurück, wenn er sich schließt. **Ein Handler startet ihn und kehrt zurück; er wartet nie mit `await` auf
ihn**, denn der Handler hält die Schleife, die den Dialog zeichnen würde. `execute()` löst eine Ausnahme aus, wenn Sie
es versuchen.

```python
from navkit.commands import Command
from navkit.widget import Widget


class FindFiles(Command):
    title = "Find"


class Browser(Widget):
    async def on_find_files(self, event: FindFiles) -> bool:
        self.spawn(self.find())          # start it; do not await it here
        return True

    async def find(self) -> None:
        from mypackage.find_dialog import FindDialog

        answer = await FindDialog().execute(self.application)
        if answer is None:               # Cancel, Esc or the close icon
            return
        mask, case, hidden, where = answer
        ...
```

Ein Meldungsfenster braucht kein eigenes Dokument:

```python
from navkit.i18n import tr
from navml.widgets import Dialog


async def confirm_delete(app, name: str) -> bool:
    answer = await Dialog(
        title=tr("Delete"),
        prompt=tr("Delete {name}?").format(name=name),
        buttons="yes-no",
    ).execute(app)
    return answer is True
```

## Ein in Python gebauter Dialog, headless ausgeführt

Dasselbe geht ganz ohne Markup. Die Kinder eines Dialogs behalten die Geometrie, die sie bekommen:

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import CheckBoxes, Dialog, Field
from navigator.testing import FakeTerminal, Until, run_app


class AskName(Dialog):
    def __init__(self, **kwargs) -> None:
        super().__init__(title="Name", modal_width=40, modal_height=9, **kwargs)
        self.name_field = Field(parent=self, x=2, y=2, width=36, label_text="~N~ame", label_width=6)
        self.upper = CheckBoxes(parent=self, x=2, y=4, width=36, height=1, items=["~U~pper case"])

    def accept(self):
        text = self.name_field.value
        return text.upper() if self.upper.value & 1 else text


answers = []


async def ask(app: Application) -> None:
    answers.append(await AskName().execute(app))


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(ask(app)),
    *[KeyEvent(key=c, char=c) for c in "ada"],
    KeyEvent(key="u", alt=True),        # Alt+U ticks "Upper case"
    KeyEvent(key="enter"),              # the default button: OK
    Until(lambda app: answers),
])
assert answers == ["ADA"]
```

## Validierung

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) wird gefragt, bevor OK den Dialog
schließt. Geben Sie False zurück, damit er mit dem, was der Benutzer eingegeben hat, offen bleibt; den Grund nennen Sie
selbst.

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class PortDialog(Dialog):
    def valid(self) -> bool:
        text = self.port.value.strip()
        if text.isdigit() and 0 < int(text) < 65536:
            return True
        self.prompt = "A port is a number from 1 to 65535."
        self.port.entry.focus()
        return False

    def accept(self) -> Any:
        return int(self.port.value)
```

Das Nachfragen vor dem Verwerfen (Esc, das Schließsymbol, ein Klick außerhalb) übernehmen
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) und
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), dasselbe Paar, das ein
Fenster hat (siehe [Fenster und Menüs](10-windows-and-menus.md#vor-dem-schließen-nachfragen)).

Aus Python schließt [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) einen Dialog
mit dieser Antwort.

## Vier Regeln

- **Ein Handler startet einen Dialog; er wartet nicht auf ihn.** `self.spawn(self.work())`, dann
  `await dialog.execute()` innerhalb von `work`.
- **Die Geometrie eines Dialogs ist gebunden.** Setzen Sie `modal_width`/`modal_height`, nie `width`/`height`: Eine
  feste Größe wird beim Anzeigen des Dialogs mit Vollbild überschrieben, und eine Zuweisung über die Bindung der
  Basisklasse löst eine Ausnahme aus.
- **Die Steuerelemente eines abgeleiteten Dialogs kommen im Baum nach den Schaltflächen seiner Basisklasse.** `Dialog`
  verschiebt seine eigenen Schaltflächen an das Ende der Tab-Reihenfolge; ein Dialog mit eigenen Schaltflächen führt
  sie in `buttons_row` auf.
- **Effekte gehören in `mounted()`, nicht in `__init__`**, denn ein Dialog wird beim Schließen entfernt, und das
  verwirft sie.

## Layouts

Ein Layout platziert seine Kinder; sie bekommen kein `x`/`y`/`anchors`. Jedes Kind verlangt Platz mit Stilhinweisen:
`basis` (Zellen), `grow` (Anteil am verbleibenden Platz, standardmäßig 1).

```nml
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.layout.horizontal_layout import HorizontalLayout

TwoLists(HorizontalLayout):
    spacing: 1

    ListViewer:
        id: left
        style:
            basis: 20
            grow: 0

    ListViewer:
        id: right
```

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` und `StackLayout` liegen in `navml/widgets/layout/`.
