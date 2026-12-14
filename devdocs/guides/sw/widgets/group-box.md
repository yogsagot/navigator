<!-- source: 9e5d10a7bc22 -->
# GroupBox

Fremu moja yenye kichwa inayozunguka vidhibiti vinavyohusiana, kama *Taarifa za mfumo* ya DOS Navigator ilivyochora visanduku vyake: mwonekano wenye fremu wa Turbo Vision wenye lebo kwenye mstari wake wa juu. Kamwe haichukui kibodi; vidhibiti vilivyo ndani yake ndivyo huichukua.

![Kisanduku cha kikundi chenye kichwa Options kinachozunguka visanduku viwili vya kuteua](../../en/widgets/shots/group-box.svg)

## Katika markup

Watoto huwekwa katika viwianishi vya kisanduku chenyewe; fremu huchukua safu na safu wima ya nje kila upande, kwa hiyo seli ya kwanza iliyo huru ni `x: 1`, `y: 1`.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## Katika Python

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `title` | `""` | Maelezo kwenye ukingo wa juu, seli mbili ndani, na nafasi tupu kila upande; mfuatano wa `~A~` huchorwa kwa rangi ya njia ya mkato. Tupu: hakuna maelezo. |

| Sifa ya mtindo | Chaguomsingi | Ni nini |
|---|---|---|
| `border` | `single` | Herufi za fremu: mojawapo ya seti za herufi za visanduku (`single`, `double`...). |

Sehemu zake ni `title` na `shortcut`, ili laha ya mitindo ipake rangi maelezo na herufi yake iliyowekewa alama.

## Tazama pia

- [`GroupBox` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Laha za mitindo](../06-stylesheets.md)
