<!-- source: ea6e78e6edaf -->
# DropDown

Ang kahong ibinababa ng isang button sa ibabaw ng isang linya ng dialog box: may frame, may anino, inilalatag sa
ibabaw ng dialog box bilang modal, at inaalis muli sa pamamagitan ng Esc, ng isang pagpili o ng pag-click sa labas
nito. Hindi ito widget na inilalagay mo kundi ang base na pinagsasaluhan ng tatlong drop-down ng library --
[HistoryList](history-list.md) (isang listahan), ang `Calendar` ng [DateButton](date-button.md) (isang buwan) at ang
`TimePicker` ng [TimeButton](time-button.md) (mukha ng orasan) -- at ang base ng sarili mong drop-down.

![Isang choice field na ibinaba ang listahan nito ng mga user sa ibabaw ng dialog box](../../en/widgets/shots/drop-down.svg)

## Sa markup

Hindi kailanman idinedeklara ang drop-down: ang button na nagbababa nito ang idinedeklara. Dito, ibinababa ng `▐↓▌`
ng isang [ChoiceField](choice-field.md) ang isang `HistoryList` ng mga `choices` nito:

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

## Sa Python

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

Ibinababa ito mula sa code ng `dialog.owner.entry.drop()`, gaya ng ginagawa ng isang key o ng pag-click sa linya.

## Sariling drop-down

I-mix in ang `DropDown` pagkatapos ng view na ito, ilagay ito gamit ang `pin_rect` sa mga coordinate ng screen at
ibigay ito sa `overlay` ng application. Inaalis ito ng `close()`:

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

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `close_on_outside_click` | `True` | Kung isinasara ito ng pag-click sa labas, gaya ng Esc. |
| `shadow` | `True` | Naglalabas ng anino ng window (isang class attribute). |

Modal ito mula sa simula: nananatili rito ang keyboard hanggang sa magsara ito.

## Mga key

| Key | Ginagawa nito |
|---|---|
| Esc | Isinasara ito nang walang pinipili |
| Enter, i-double-click | Pumili (ang sariling `choose()` ng view) |

Nauuna ang sariling mga key ng view: gumagalaw ang `HistoryList` sa mga arrow at naghahanap habang nagta-type ka.

## Tingnan din

- [`DropDown` sa sanggunian ng library](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
