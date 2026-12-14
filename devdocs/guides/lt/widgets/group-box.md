<!-- source: 9e5d10a7bc22 -->
# GroupBox

Pavadintas viengubas rėmelis aplink susijusius valdymo elementus, kaip savo langelius piešė DOS Navigator sistemos
informacija: Turbo Vision įrėmintas vaizdas su užrašu viršutinėje eilutėje. Jis niekada negauna klaviatūros; ją gauna
jo viduje esantys valdymo elementai.

![Grupės rėmelis su pavadinimu Options aplink du žymimuosius langelius](../../en/widgets/shots/group-box.svg)

## Žymėjime

Vaikai išdėstomi paties rėmelio koordinatėmis; rėmelis užima kraštinę eilutę ir stulpelį kiekvienoje pusėje, todėl
pirmasis laisvas langelis yra `x: 1`, `y: 1`.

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

## Python kalba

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

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `title` | `""` | Antraštė viršutiniame krašte, per du langelius nuo kampo, su tarpu iš abiejų pusių; `~A~` atkarpa piešiama sparčiojo klavišo spalva. Tuščia: antraštės nėra. |

| Stiliaus savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `border` | `single` | Rėmelio simboliai: vienas iš rėmelių simbolių rinkinių (`single`, `double`...). |

Jo dalys yra `title` ir `shortcut`, kad stilių lapas galėtų nuspalvinti antraštę ir jos pažymėtą raidę.

## Taip pat žr.

- [`GroupBox` bibliotekos žinyne](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Stilių lapai](../06-stylesheets.md)
