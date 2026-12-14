<!-- source: ea6e78e6edaf -->
# DropDown

Okvir, ki ga gumb spusti nad vrstico pogovornega okna: z okvirjem, s senco, položen čez pogovorno okno kot modalno okno
in spet umaknjen s tipko Esc, z izbiro ali s klikom zunaj njega. To ni gradnik, ki ga postavite sami, ampak osnova, ki
si jo delijo trije spustni seznami knjižnice -- [HistoryList](history-list.md) (seznam), `Calendar` gumba
[DateButton](date-button.md) (mesec) in `TimePicker` gumba [TimeButton](time-button.md) (številčnica ure) -- ter
osnova vašega lastnega.

![Polje z izbiro, čigar seznam uporabnikov je spuščen čez pogovorno okno](../../en/widgets/shots/drop-down.svg)

## V oznakah

Spustni seznam se nikoli ne deklarira: deklarira se gumb, ki ga spusti. Tu `▐↓▌` polja
[ChoiceField](choice-field.md) spusti `HistoryList` njegovih `choices`:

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

## V Pythonu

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

`dialog.owner.entry.drop()` ga spusti iz kode, tako kot to stori tipka ali klik na vrstico.

## Lasten spustni seznam

Primešajte `DropDown` za pogledom, ki ga predstavlja, postavite ga s `pin_rect` v zaslonskih koordinatah in ga
predajte aplikacijinemu `overlay`. `close()` ga umakne:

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

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `close_on_outside_click` | `True` | Ali ga klik zunaj zapre, tako kot Esc. |
| `shadow` | `True` | Meče senco kot okno (atribut razreda). |

Modalen je od začetka: tipkovnica ostane v njem, dokler se ne zapre.

## Tipke

| Tipka | Kaj naredi |
|---|---|
| Esc | Ga zapre, ne da bi kaj izbral |
| Enter, dvoklik | Izbere (pogledov lastni `choose()`) |

Pogledove lastne tipke imajo prednost: `HistoryList` se premika s puščicami in išče, ko tipkate.

## Glejte tudi

- [`DropDown` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
