<!-- source: ab11515117ab -->
# CheckBoxes

Слупок незалежных сцяжкоў «уключана/выключана»: `TCheckBoxes` з Turbo Vision. Яго `value` — адзін лік, па біце на пункт, так што тры сцяжкі, з якіх адзначаны першы і апошні, чытаюцца як `0b101`. Гэта [Cluster](cluster.md), як і [RadioButtons](radio-buttons.md).

![Тры сцяжкі ў дыялогу: першы і апошні адзначаны, сярэдні ў нявызначаным стане](../../en/widgets/shots/check-boxes.svg)

## У разметцы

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

Пачатковыя адзнакі задавайце з Python, лікам: `dialog.options.value = 0b101`.

## У Python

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

Чытайце назад па біце або па подпісе:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` паказвае сцяжок як `[?]`, ні ўключаным, ні выключаным: адзін дыялог над некалькімі рэчамі, якія не супадаюць. Такі біт у `value` выключаны. Націсканне пераводзіць яго ва ўключаны стан; біт з `tristate` можа зноў вярнуцца ў `[?]`.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `items` | `[]` | Подпісы, кожны з неабавязковай літарай `~A~`. |
| `value` | `0` | Адзначаныя сцяжкі, біт *i* для пункта *i*. |
| `mixed` | `0` | Сцяжкі, паказаныя як `[?]`. |
| `tristate` | `0` | Сцяжкі, якія націсканне можа вярнуць у `[?]`. |
| `sel` | `0` | Пункт, на якім стаіць клавіятура; яго перамяшчэнне нічога не адзначае. |
| `enable_mask` | `-1` | Пункты, якія можна змяняць, па біце на кожны; скінуты біт робіць пункт неактыўным (шэрым). |
| `tooltips` | `[]` | Падказка кожнага пункта, у адпаведнасці з `items`. |
| `checked` | | Адзначаныя подпісы без знакаў `~` (толькі для чытання). |

Радкі, якія не змяшчаюцца ў `height`, працягваюцца ў наступным слупку. Адзнакі ідуць за `--marks` праграмы (`[X]`, `[■]`...) або за ўласцівасцю стылю `look`.

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| Up, Down, Home, End | Перамяшчаюць паміж пунктамі |
| Left, Right | Наступны слупок, калі іх некалькі |
| Space | Адзначае пункт або здымае адзнаку |
| Alt+літара, літара | Адзначае або здымае адзнаку з пункта, подпіс якога пазначае гэтую літару |

Пстрычка адзначае пункт пад паказальнікам мышы.

## Глядзіце таксама

- [`CheckBoxes` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
