<!-- source: ea6e78e6edaf -->
# DropDown

Boksen en knapp folder ut over en linje i en dialogboks: med ramme, med skygge, lagt over dialogboksen som en modal, og tatt ned igjen av Esc, av et valg eller av et klikk utenfor den. Det er ikke en widget du plasserer, men grunnlaget de tre nedtrekkslistene i biblioteket deler -- [HistoryList](history-list.md) (en liste), [DateButton](date-button.md)s `Calendar` (en måned) og [TimeButton](time-button.md)s `TimePicker` (en urskive) -- og grunnlaget for en egen.

![Et valgfelt med listen over brukere foldet ut over dialogboksen](../../en/widgets/shots/drop-down.svg)

## I markering

En nedtrekksliste deklareres aldri; det er knappen som folder den ut, som deklareres. Her folder `▐↓▌` i et [ChoiceField](choice-field.md) ut en `HistoryList` med feltets `choices`:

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

`dialog.owner.entry.drop()` folder den ut fra kode, slik en tast eller et klikk på linjen gjør.

## En egen nedtrekksliste

Bland inn `DropDown` etter visningen den er, plasser den med `pin_rect` i skjermkoordinater og gi den til programmets `overlay`. `close()` tar den ned:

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

| Egenskap | Standard | Hva den er |
|---|---|---|
| `close_on_outside_click` | `True` | Om et klikk utenfor lukker den, slik Esc gjør. |
| `shadow` | `True` | Kaster et vindus skygge (et klasseattributt). |

Den er modal fra starten av: tastaturet blir i den til den lukkes.

## Taster

| Tast | Hva den gjør |
|---|---|
| Esc | Lukk den uten å velge noe |
| Enter, dobbeltklikk | Velg (visningens egen `choose()`) |

Visningens egne taster kommer først: en `HistoryList` flytter seg med piltastene og søker mens du skriver.

## Se også

- [`DropDown` i bibliotekreferansen](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
