<!-- source: 9e5d10a7bc22 -->
# GroupBox

Өзара байланысты басқару элементтерін қоршайтын, тақырыбы бар бір сызықты жақтау, DOS Navigator-дың *Жүйе ақпараты* өз қорапшаларын осылай сызатын: Turbo Vision-ның үстіңгі жолында жазуы бар жақтаулы көрінісі. Ол ешқашан пернетақтаны алмайды; оның ішіндегі басқару элементтері алады.

![Екі жалаушаны қоршаған, Options деп аталған топ жақтауы](../../en/widgets/shots/group-box.svg)

## Белгілеуде

Еншілес виджеттер жақтаудың өз координаттарында орналастырылады; жақтау әр жақтағы сыртқы жол мен бағанды алады, сондықтан бірінші бос ұяшық -- `x: 1`, `y: 1`.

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

## Python-да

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

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `title` | `""` | Үстіңгі жиектегі жазу, екі ұяшық ішкері, екі жағында бір бос орыннан; `~A~` бөлігі жылдам перне түсімен сызылады. Бос болса: жазу жоқ. |

| Стиль қасиеті | Әдепкі | Бұл не |
|---|---|---|
| `border` | `single` | Жақтау таңбалары: жақтау таңбалар жиындарының бірі (`single`, `double`...). |

Оның бөліктері -- `title` және `shortcut`, стильдер кестесі жазуды және оның белгіленген әрпін бояуы үшін.

## Сондай-ақ қараңыз

- [`GroupBox` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Стильдер кестелері](../06-stylesheets.md)
