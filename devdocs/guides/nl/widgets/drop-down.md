<!-- source: ea6e78e6edaf -->
# DropDown

Het vak dat een knop over een regel van een dialoogvenster openklapt: omkaderd, met een schaduw, als modaal over het
dialoogvenster gelegd, en weer weggehaald door Esc, door een keuze of door een klik ernaast. Het is geen widget die u
plaatst, maar de basis die de drie uitklaplijsten van de bibliotheek delen -- [HistoryList](history-list.md) (een
lijst), de `Calendar` van de [DateButton](date-button.md) (een maand) en de `TimePicker` van de
[TimeButton](time-button.md) (een wijzerplaat) -- en de basis van een eigen uitklaplijst.

![Een keuzeveld met zijn lijst van gebruikers opengeklapt over het dialoogvenster](../../en/widgets/shots/drop-down.svg)

## In opmaak

Een uitklaplijst wordt nooit gedeclareerd: de knop die haar openklapt wel. Hier klapt de `▐↓▌` van een
[ChoiceField](choice-field.md) een `HistoryList` van zijn `choices` open:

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

`dialog.owner.entry.drop()` klapt haar vanuit code open, zoals een toets of een klik op de regel dat doet.

## Een eigen uitklaplijst

Meng `DropDown` in na de view die het is, plaats het met `pin_rect` in schermcoördinaten en geef het aan de `overlay`
van de applicatie. `close()` haalt het weg:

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

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `close_on_outside_click` | `True` | Of een klik erbuiten het sluit, zoals Esc doet. |
| `shadow` | `True` | Werpt de schaduw van een venster (een klasse-attribuut). |

Het is vanaf het begin modaal: het toetsenbord blijft erin tot het sluit.

## Toetsen

| Toets | Wat het doet |
|---|---|
| Esc | Sluit het zonder iets te kiezen |
| Enter, dubbelklik | Kiest (de eigen `choose()` van de view) |

De eigen toetsen van de view gaan voor: een `HistoryList` beweegt met de pijltoetsen en zoekt terwijl u typt.

## Zie ook

- [`DropDown` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
