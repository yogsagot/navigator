<!-- source: c5da391243bf -->
# InputLine

Karetkaly, redaktirlenýän bir setir tekst: Turbo Vision-yň `TInputLine`-y. Adatça ol dialog penjiresinde, köplenç ýazgy we taryh düwmesini goşýan [Field](field.md)-yň içinde durýar.

![Dialog penjiresinde «readme.txt» saklaýan girizme setiri](../../en/widgets/shots/input-line.svg)

## Belgilemede

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value`-a başlangyç baha berilýär, ol hiç haçan baglanmaýar: widjet oňa her düwme basylanda özi baha berýär. Başlangyç teksti Python-dan (`dialog.new_name.value = "readme.txt"`) ýa-da konstruktoryň açar sözli argumenti hökmünde beriň.

## Python-da

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

Teksti `accept()`-den ýa-da dialog penjiresi jogap berenden soň yzyna okaň: `name.value`.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `value` | `""` | Tekst. Başlangyç baha berilýär, hiç haçan baglanmaýar. |
| `max_length` | `0` | Kabul edýän iň uzyn teksti; `0` çäksiz diýmekdir. |
| `password` | `False` | Her nyşany `*` görnüşinde görkezýär we ondan hiç zady göçürmeýär. |

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| Left, Right, Home, End | Karetkany süýşürýär; Ctrl+Left/Right sözler boýunça; Shift bilen saýlaýar |
| Backspace, Delete | Bir nyşany ýa-da saýlanany pozýar |
| Ctrl+Insert, Ctrl+C | Saýlanany göçürýär |
| Shift+Insert, Ctrl+V | Goýýar |
| Down | Setiriň taryhy bar bolsa, ony aşak açýar |

Basmak karetkany syçan görkezijisiniň astyna goýýar, süýremek saýlaýar, iki gezek basmak bolsa sözi saýlaýar.

## Şeýle hem serediň

- [`InputLine` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
