<!-- source: c5da391243bf -->
# InputLine

Mstari mmoja wa maandishi yanayoharirika wenye kishale cha kuandika (caret): `TInputLine` ya Turbo Vision. Kwa kawaida hukaa katika kisanduku cha mazungumzo, mara nyingi ndani ya [Field](field.md), inayoongeza maelezo na kitufe cha historia.

![Mstari wa ingizo katika kisanduku cha mazungumzo, ukishikilia "readme.txt"](../../en/widgets/shots/input-line.svg)

## Katika markup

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

`value` hupewa thamani ya kuanzia, haifungwi kamwe: wijeti huiwekea thamani kila kitufe kinapobonyezwa. Toa maandishi ya kuanzia kutoka Python (`dialog.new_name.value = "readme.txt"`) au kama hoja ya neno kuu ya kiunda (constructor keyword).

## Katika Python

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

Soma maandishi tena kutoka `accept()` au baada ya kisanduku kujibu: `name.value`.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `value` | `""` | Maandishi. Hupewa thamani ya kuanzia, haifungwi kamwe. |
| `max_length` | `0` | Maandishi marefu zaidi inayokubali; `0` kwa bila kikomo. |
| `password` | `False` | Huonyesha kila herufi kama `*` na hainakili chochote chake. |

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| Left, Right, Home, End | Husogeza kishale cha kuandika; Ctrl+Left/Right kwa maneno; pamoja na Shift, huteua |
| Backspace, Delete | Hufuta herufi, au uteuzi |
| Ctrl+Insert, Ctrl+C | Hunakili uteuzi |
| Shift+Insert, Ctrl+V | Hubandika |
| Down | Hukunjua historia, mstari unapokuwa nayo |

Kubonyeza kipanya huweka kishale cha kuandika chini ya kielekezi cha kipanya, kuburuta huteua na kubofya mara mbili huteua neno.

## Tazama pia

- [`InputLine` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
