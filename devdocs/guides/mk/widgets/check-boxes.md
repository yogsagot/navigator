<!-- source: ab11515117ab -->
# CheckBoxes

Колона независни полиња за избор што се вклучуваат и исклучуваат: `TCheckBoxes` од Turbo Vision. Неговата `value` е
еден број, по еден бит за секоја ставка, па три полиња од кои се штиклирани првото и последното се читаат како
`0b101`. Тоа е [Cluster](cluster.md), како и [RadioButtons](radio-buttons.md).

![Три полиња за избор во дијалог, првото и последното штиклирани, средното мешано](../../en/widgets/shots/check-boxes.svg)

## Во јазикот за означување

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

Почетните штиклирања задајте ги од Python, како број: `dialog.options.value = 0b101`.

## Во Python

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

Прочитајте го назад по бит или по натпис:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` прикажува поле како `[?]`, ниту вклучено ниту исклучено: еден дијалог над повеќе работи што не се согласуваат.
Таков бит е исклучен во `value`. Притискање го префрла во вклучено; бит во `tristate` може повторно да се врати во
`[?]`.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `items` | `[]` | Натписите, секој со опционална буква `~A~`. |
| `value` | `0` | Штиклираните полиња, бит *i* за ставката *i*. |
| `mixed` | `0` | Полињата прикажани како `[?]`. |
| `tristate` | `0` | Полињата што притискање може да ги врати во `[?]`. |
| `sel` | `0` | Ставката на која е тастатурата; поместувањето не штиклира ништо. |
| `enable_mask` | `-1` | Ставките што може да се менуваат, по еден бит; исчистен бит ја прави ставката сива. |
| `tooltips` | `[]` | Советот на секоја ставка, усогласено со `items`. |
| `checked` | | Штиклираните натписи без ознаките `~` (само за читање). |

Редовите што не собираат во `height` продолжуваат во друга колона. Ознаките го следат `--marks` на апликацијата
(`[X]`, `[■]`...) или својството на стилот `look`.

## Тастери

| Тастер | Што прави |
|---|---|
| Up, Down, Home, End | Поместување меѓу ставките |
| Left, Right | Следната колона, кога ги има повеќе |
| Space | Ја штиклира или одштиклира ставката |
| Alt+буква, буква | Ја штиклира или одштиклира ставката чиј натпис ја означува буквата |

Клик ја штиклира ставката под покажувачот.

## Видете исто така

- [`CheckBoxes` во референцата за библиотеката](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
