<!-- source: ea6e78e6edaf -->
# DropDown

Düwmäniň dialog penjiresiniň setiriniň üstüne açýan gutusy: çarçuwaly, kölege taşlaýan, dialog penjiresiniň üstüne
modal hökmünde goýlan, Esc, saýlaw ýa-da daşyndan basmak bilen ýene aýrylýan. Ol siziň goýýan widjetiňiz däl-de,
kitaphananyň üç açylýan sanawynyň umumy esasy -- [HistoryList](history-list.md) (sanaw),
[DateButton](date-button.md)-yň `Calendar`-y (aý) we [TimeButton](time-button.md)-yň `TimePicker`-i (sagat ýüzi) --
hem-de öz açylýan sanawyňyzyň esasy.

![Dialog penjiresiniň üstünde ulanyjylar sanawy açylan saýlaw meýdany](../../en/widgets/shots/drop-down.svg)

## Belgilemede

Açylýan sanaw hiç haçan yglan edilmeýär: ony açýan düwme yglan edilýär. Bu ýerde [ChoiceField](choice-field.md)-yň
`▐↓▌`-i onuň `choices`-iniň `HistoryList`-ini açýar:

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

## Python-da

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

`dialog.owner.entry.drop()` ony koddan açýar, düwme ýa-da setire basmak edişi ýaly.

## Öz açylýan sanawyňyz

`DropDown`-y ol bolan görnüşden (view) soň garyşdyryň, ony ekran koordinatlarynda `pin_rect` bilen ýerleşdiriň we
programmanyň `overlay`-ine beriň. `close()` ony aýyrýar:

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

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `close_on_outside_click` | `True` | Daşyndan basmagyň ony Esc ýaly ýapýandygy. |
| `shadow` | `True` | Penjiräniň kölegesini taşlaýar (klas atributy). |

Ol başdan modaldyr: ýapylýança klawiatura onda galýar.

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| Esc | Hiç zat saýlaman ýapmak |
| Enter, iki gezek basmak | Saýlamak (görnüşiň öz `choose()`-y) |

Ilki görnüşiň öz düwmeleri gelýär: `HistoryList` peýkamlar bilen hereket edýär we ýazdygyňyzça gözleýär.

## Şeýle hem serediň

- [`DropDown` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
