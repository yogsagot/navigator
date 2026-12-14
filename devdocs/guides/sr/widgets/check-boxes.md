<!-- source: ab11515117ab -->
# CheckBoxes

Колона независних поља која се укључују и искључују: `TCheckBoxes` из Turbo Vision-а. Његов `value` је један број,
по један бит за сваку ставку, па три поља од којих су потврђена прво и последње дају `0b101`. То је
[Cluster](cluster.md), као и [RadioButtons](radio-buttons.md).

![Три поља за потврду у дијалогу: прво и последње потврђено, средње мешовито](../../en/widgets/shots/check-boxes.svg)

## У означавању

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Потврде поставите из Python-а, као број: `dialog.options.value = 0b101`.

## У Python-у

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Прочитајте их назад по биту или по натпису:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` приказује поље као `[?]`, ни укључено ни искључено: један дијалог над више ствари које се не слажу. Такав
бит је у `value` искључен. Притисак га пребацује на укључено; бит у `tristate` може поново да се врати на `[?]`.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `items` | `[]` | Натписи, сваки са необавезним словом `~A~`. |
| `value` | `0` | Потврђена поља, бит *i* за ставку *i*. |
| `mixed` | `0` | Поља приказана као `[?]`. |
| `tristate` | `0` | Поља која притисак може да врати на `[?]`. |
| `sel` | `0` | Ставка на којој је тастатура; њено померање ништа не потврђује. |
| `enable_mask` | `-1` | Ставке које се могу мењати, по бит за сваку; обрисан бит засивљује ставку. |
| `tooltips` | `[]` | Савет сваке ставке, упоредо са `items`. |
| `checked` | | Потврђени натписи без ознака `~` (само за читање). |

Редови којих има више него што `height` прима настављају се у следећој колони. Ознаке прате апликацијин `--marks`
(`[X]`, `[■]`...) или својство стила `look`.

## Тастери

| Тастер | Шта ради |
|---|---|
| Up, Down, Home, End | Померају између ставки |
| Left, Right | Следећа колона, када их има више |
| Space | Потврђује ставку или уклања потврду |
| Alt+слово, слово | Потврђује или уклања потврду ставке чији натпис га означава |

Клик потврђује ставку испод показивача.

## Видети такође

- [`CheckBoxes` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
