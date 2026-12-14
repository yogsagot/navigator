<!-- source: ea6e78e6edaf -->
# DropDown

Boksen, en knap folder ud over en dialogboks' linje: med ramme, med skygge, lagt over dialogboksen som en modal og
taget ned igen med Esc, med et valg eller med et klik uden for den. Den er ikke en widget, du placerer, men det
grundlag, bibliotekets tre drop-down-lister deler -- [HistoryList](history-list.md) (en liste),
[DateButton](date-button.md)s `Calendar` (en måned) og [TimeButton](time-button.md)s `TimePicker` (en urskive) --
og grundlaget for en af dine egne.

![Et valgfelt med sin liste over brugere foldet ud over dialogboksen](../../en/widgets/shots/drop-down.svg)

## I markup

En drop-down-liste erklæres aldrig: det gør knappen, der folder den ud. Her folder en [ChoiceField](choice-field.md)s
`▐↓▌` en `HistoryList` med dens `choices` ud:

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

`dialog.owner.entry.drop()` folder den ud fra kode, som en tast eller et klik på linjen gør.

## En drop-down-liste af din egen

Bland `DropDown` ind efter det view, den er, placér den med `pin_rect` i skærmkoordinater, og giv den til
applikationens `overlay`. `close()` tager den ned:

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

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `close_on_outside_click` | `True` | Om et klik udenfor lukker den, som Esc gør. |
| `shadow` | `True` | Kaster et vindues skygge (en klasseattribut). |

Den er modal fra begyndelsen: tastaturet bliver i den, indtil den lukker.

## Taster

| Tast | Hvad den gør |
|---|---|
| Esc | Luk den uden at vælge noget |
| Enter, dobbeltklik | Vælg (viewets egen `choose()`) |

Viewets egne taster kommer først: en `HistoryList` flytter sig med piletasterne og søger, mens du skriver.

## Se også

- [`DropDown` i biblioteksreferencen](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
