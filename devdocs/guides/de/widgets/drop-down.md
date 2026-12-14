<!-- source: ea6e78e6edaf -->
# DropDown

Das Feld, das eine Schaltfläche über der Zeile eines Dialogs aufklappt: gerahmt, mit Schatten, als Modal über den Dialog gelegt und wieder entfernt durch Esc, durch eine Auswahl oder durch einen Klick daneben. Es ist kein Widget, das Sie platzieren, sondern die gemeinsame Basis der drei Aufklappfelder der Bibliothek -- [HistoryList](history-list.md) (eine Liste), der `Calendar` des [DateButton](date-button.md) (ein Monat) und der `TimePicker` des [TimeButton](time-button.md) (ein Zifferblatt) -- und die Basis eines eigenen.

![Ein Auswahlfeld, dessen Benutzerliste über dem Dialog aufgeklappt ist](../../en/widgets/shots/drop-down.svg)

## In Markup

Ein Aufklappfeld wird nie deklariert, sondern die Schaltfläche, die es aufklappt. Hier klappt das `▐↓▌` eines [ChoiceField](choice-field.md) eine `HistoryList` seiner `choices` auf:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## In Python

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` klappt es aus dem Code auf, wie es eine Taste oder ein Klick auf die Zeile tut.

## Ein eigenes Aufklappfeld

Mischen Sie `DropDown` nach der View ein, die es ist, platzieren Sie es mit `pin_rect` in Bildschirmkoordinaten und übergeben Sie es an `overlay` der Anwendung. `close()` entfernt es:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `close_on_outside_click` | `True` | Ob ein Klick außerhalb es schließt, wie Esc. |
| `shadow` | `True` | Wirft den Schatten eines Fensters (ein Klassenattribut). |

Es ist von Anfang an modal: Die Tastatur bleibt darin, bis es sich schließt.

## Tasten

| Taste | Wirkung |
|---|---|
| Esc | Schließen, ohne etwas zu wählen |
| Enter, Doppelklick | Wählen (das eigene `choose()` der View) |

Die eigenen Tasten der View kommen zuerst: Eine `HistoryList` bewegt sich mit den Pfeiltasten und sucht beim Tippen.

## Siehe auch

- [`DropDown` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md), [TimeButton](time-button.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
