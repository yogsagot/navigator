<!-- source: ea6e78e6edaf -->
# DropDown

Kast, mille nupp avab dialoogiakna rea kohale: raamitud, varjuga, dialoogi peale modaalsena asetatud ning Esc-i,
valiku või sellest mööda tehtud klõpsuga jälle eemaldatud. See pole vidin, mida paigutate, vaid alus, mida jagavad
teegi kolm ripploendit -- [HistoryList](history-list.md) (loend), [DateButton](date-button.md)'i `Calendar` (kuu) ja
[TimeButton](time-button.md)'i `TimePicker` (kellasihverplaat) -- ning ka teie enda ripploendi alus.

![Valikuväli, mille kasutajate loend on avatud dialoogiakna kohale](../../en/widgets/shots/drop-down.svg)

## Märgistuses

Ripploendit ei deklareerita kunagi, deklareeritakse nupp, mis selle avab. Siin avab [ChoiceField](choice-field.md)'i
`▐↓▌` oma omaduse `choices` loendi `HistoryList`:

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

## Pythonis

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

`dialog.owner.entry.drop()` avab selle koodist, nagu klahv või klõps real seda teeb.

## Oma ripploend

Segage `DropDown` sisse vaate järel, mis see on, paigutage see meetodiga `pin_rect` ekraanikoordinaatides ja andke
rakenduse meetodile `overlay`. `close()` eemaldab selle:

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

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `close_on_outside_click` | `True` | Kas klõps väljaspool sulgeb selle, nagu Esc. |
| `shadow` | `True` | Heidab akna varju (klassi atribuut). |

See on algusest peale modaalne: klaviatuur jääb sellesse, kuni see sulgub.

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| Esc | Sulgeb selle, midagi valimata |
| Enter, topeltklõps | Valib (vaate enda `choose()`) |

Vaate enda klahvid tulevad esimesena: `HistoryList` liigub nooltega ja otsib trükkimise ajal.

## Vaata ka

- [`DropDown` teegi teatmikus](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
