<!-- source: ea6e78e6edaf -->
# DropDown

Rutan som en knapp fäller ut över en rad i en dialogruta: inramad, med skugga, lagd över dialogrutan som en modal
ruta och borttagen igen med Esc, med ett val eller med ett klick utanför den. Det är ingen widget som du placerar,
utan basen som bibliotekets tre rullgardinslistor delar -- [HistoryList](history-list.md) (en lista),
[DateButton](date-button.md)s `Calendar` (en månad) och [TimeButton](time-button.md)s `TimePicker` (en urtavla) --
och basen för en egen.

![Ett valfält med sin lista över användare utfälld över dialogrutan](../../en/widgets/shots/drop-down.svg)

## I märkspråket

En rullgardinslista deklareras aldrig: det gör knappen som fäller ut den. Här fäller ett
[ChoiceField](choice-field.md)s `▐↓▌` ut en `HistoryList` med dess `choices`:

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

## I Python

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

`dialog.owner.entry.drop()` fäller ut den från kod, som en tangent eller ett klick på raden gör.

## En egen rullgardinslista

Blanda in `DropDown` efter den vy den är, placera den med `pin_rect` i skärmkoordinater och lämna den till
programmets `overlay`. `close()` tar bort den:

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

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `close_on_outside_click` | `True` | Om ett klick utanför stänger den, som Esc gör. |
| `shadow` | `True` | Kastar ett fönsters skugga (ett klassattribut). |

Den är modal från början: tangentbordet stannar i den tills den stängs.

## Tangenter

| Tangent | Vad den gör |
|---|---|
| Esc | Stäng den utan att välja något |
| Enter, dubbelklick | Välj (vyns egen `choose()`) |

Vyns egna tangenter kommer först: en `HistoryList` flyttar med piltangenterna och söker medan du skriver.

## Se även

- [`DropDown` i biblioteksreferensen](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
