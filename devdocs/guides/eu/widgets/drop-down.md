<!-- source: ea6e78e6edaf -->
# DropDown

Botoi batek elkarrizketa-koadro baten lerroaren gainean zabaltzen duen koadroa: markoduna, itzala botatzen duena,
elkarrizketa-koadroaren gainean modal gisa jarria, eta Esc teklarekin, aukera batekin edo kanpoko klik batekin berriro
kentzen dena. Ez da zuk jartzen duzun widget bat, baizik eta liburutegiaren hiru zerrenda zabalgarriek partekatzen duten
oinarria -- [HistoryList](history-list.md) (zerrenda bat), [DateButton](date-button.md) botoiaren `Calendar` (hilabete
bat) eta [TimeButton](time-button.md) botoiaren `TimePicker` (erlojuaren aurpegia) -- eta zure zerrenda zabalgarri
baten oinarria.

![Aukera-eremu bat, erabiltzaileen zerrenda elkarrizketa-koadroaren gainean zabalduta duela](../../en/widgets/shots/drop-down.svg)

## Markaketan

Zerrenda zabalgarri bat ez da inoiz deklaratzen: hura zabaltzen duen botoia bai. Hemen [ChoiceField](choice-field.md)
baten `▐↓▌` botoiak bere `choices` aukeren `HistoryList` bat zabaltzen du:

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

## Pythonen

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

`dialog.owner.entry.drop()` deiak kodetik zabaltzen du, lerroko tekla batek edo klik batek bezala.

## Zure zerrenda zabalgarri bat

Gehitu `DropDown` mixin gisa, oinarrizko klaseetan koadroa den ikuspegiaren ondoren, kokatu `pin_rect` metodoarekin pantailako koordenatuetan eta
eman aplikazioaren `overlay` metodoari. `close()` metodoak kentzen du:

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

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `close_on_outside_click` | `True` | Kanpoko klik batek ixten duen, Esc teklak bezala. |
| `shadow` | `True` | Leiho baten itzala botatzen du (klase-atributu bat). |

Hasieratik da modala: teklatua bertan geratzen da itxi arte.

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| Esc | Itxi, ezer aukeratu gabe |
| Enter, klik bikoitza | Aukeratu (ikuspegiaren beraren `choose()`) |

Ikuspegiaren beraren teklek dute lehentasuna: `HistoryList` bat geziekin mugitzen da eta idatzi ahala bilatzen du.

## Ikusi hauek ere

- [`DropDown` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
