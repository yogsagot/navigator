<!-- source: ea6e78e6edaf -->
# DropDown

Rámček, ktorý tlačidlo rozbalí nad riadkom dialógového okna: orámovaný, vrhajúci tieň, položený nad dialógové okno
ako modálny a znova odstránený klávesom Esc, voľbou alebo kliknutím mimo neho. Nie je to widget, ktorý umiestňujete,
ale základ, ktorý zdieľajú tri rozbaľovacie zoznamy knižnice -- [HistoryList](history-list.md) (zoznam), `Calendar`
z [DateButton](date-button.md) (mesiac) a `TimePicker` z [TimeButton](time-button.md) (ciferník) -- a základ
vášho vlastného.

![Pole s výberom a jeho zoznamom používateľov rozbaleným nad dialógovým oknom](../../en/widgets/shots/drop-down.svg)

## V značkovaní

Rozbaľovací zoznam sa nikdy nedeklaruje: deklaruje sa tlačidlo, ktoré ho rozbaľuje. Tu `▐↓▌` z
[ChoiceField](choice-field.md) rozbalí `HistoryList` jeho `choices`:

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

## V Pythone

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

`dialog.owner.entry.drop()` ho rozbalí z kódu, rovnako ako kláves alebo kliknutie na riadok.

## Vlastný rozbaľovací zoznam

Primiešajte `DropDown` za zobrazenie, ktorým je, umiestnite ho pomocou `pin_rect` v súradniciach obrazovky a
odovzdajte ho metóde `overlay` aplikácie. `close()` ho odstráni:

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

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `close_on_outside_click` | `True` | Či ho kliknutie mimo neho zavrie, rovnako ako Esc. |
| `shadow` | `True` | Vrhá tieň ako okno (atribút triedy). |

Je modálny od začiatku: klávesnica v ňom zostáva, kým sa nezavrie.

## Klávesy

| Kláves | Čo robí |
|---|---|
| Esc | Zavrie ho bez výberu |
| Enter, dvojklik | Výber (vlastná metóda `choose()` zobrazenia) |

Vlastné klávesy zobrazenia majú prednosť: `HistoryList` sa pohybuje šípkami a pri písaní vyhľadáva.

## Pozri tiež

- [`DropDown` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
