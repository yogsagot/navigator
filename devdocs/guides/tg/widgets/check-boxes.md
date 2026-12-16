<!-- source: ab11515117ab -->
# CheckBoxes

Сутуни қуттиҳои мустақили «фаъол/ғайрифаъол»: `TCheckBoxes`-и Turbo Vision. `value`-и он як рақам аст, барои ҳар
банд як бит, бинобар ин се қуттӣ, ки аввалин ва охиринашон қайд шудаанд, ҳамчун `0b101` хонда мешаванд. Ин
[Cluster](cluster.md) аст, мисли [RadioButtons](radio-buttons.md).

![Се қуттии интихоб дар равзанаи гуфтугӯ: аввалин ва охирин қайд шудаанд, мобайнӣ омехта аст](../../en/widgets/shots/check-boxes.svg)

## Дар нишонагузорӣ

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

Қайдҳоро аз Python ҳамчун рақам қимати аввала диҳед: `dialog.options.value = 0b101`.

## Дар Python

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

Онро аз рӯи бит ё аз рӯи навиштаҷот бозхонед:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` қуттиро ҳамчун `[?]` нишон медиҳад, на фаъол ва на ғайрифаъол: як равзанаи гуфтугӯ бар болои якчанд чиз,
ки бо ҳам мувофиқ нестанд. Чунин бит дар `value` хомӯш аст. Як пахш онро фаъол мекунад; бите, ки дар `tristate`
аст, метавонад боз ба `[?]` баргардад.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `items` | `[]` | Навиштаҷотҳо, ҳар кадом бо ҳарфи ихтиёрии `~A~`. |
| `value` | `0` | Қуттиҳои қайдшуда, бити *i* барои банди *i*. |
| `mixed` | `0` | Қуттиҳое, ки ҳамчун `[?]` нишон дода мешаванд. |
| `tristate` | `0` | Қуттиҳое, ки пахш метавонад онҳоро боз ба `[?]` баргардонад. |
| `sel` | `0` | Банде, ки клавиатура дар он аст; ҷойивазкунии он ҳеҷ чизро қайд намекунад. |
| `enable_mask` | `-1` | Бандҳое, ки тағйир дода мешаванд, ҳар кадом як бит; бити холӣ бандро хира мекунад. |
| `tooltips` | `[]` | Маслиҳати ҳар банд, мувофиқ ба `items`. |
| `checked` | | Навиштаҷотҳои қайдшуда бе аломатҳои `~` (танҳо барои хондан). |

Сатрҳое, ки аз `height` зиёдатанд, дар сутуни дигар идома меёбанд. Аломатҳо аз `--marks`-и барнома (`[X]`,
`[■]`...) ё аз хосияти услуби `look` пайравӣ мекунанд.

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Up, Down, Home, End | Байни бандҳо ҳаракат мекунад |
| Left, Right | Сутуни навбатӣ, вақте ки якчанд сутун ҳаст |
| Space | Бандро қайд мекунад ё қайдро мегирад |
| Alt+ҳарф, ҳарф | Бандеро қайд мекунад ё қайдашро мегирад, ки навиштаҷоташ ин ҳарфро нишон медиҳад |

Зер кардан банди зери нишондиҳандаи мушро қайд мекунад.

## Инчунин нигаред

- [`CheckBoxes` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
