<!-- source: 9c2100ae9b4a -->
# Tooltip

Окошко, в котором показывается `tooltip` виджета: navkit выводит его рядом с указателем, когда мышь задержалась на
виджете, у которого есть подсказка, и убирает при следующем вводе. Shift+F11 показывает подсказку того места, где
находится клавиатура, — для терминала, который не сообщает о неподвижном указателе, и для тех, кто не тянется к мыши.
Вы задаёте текст; окошко создаёт приложение.

![Диалог со вторым флажком в фокусе и его подсказкой под ним](../../en/widgets/shots/tooltip.svg)

## В разметке

`tooltip` — свойство каждого виджета, поэтому это одна строка там, где виджет объявлен:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Кластер принимает по подсказке на пункт (`tooltips`); пункт без неё показывает собственный `tooltip` кластера.
Виджет без подсказки показывает то, что говорит ближайший предок, у которого она есть.

## На Python

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

На картинке нажата Shift+F11 на втором флажке: `app.show_focus_tooltip()` делает то же из кода. Виджет, который
рисует несколько вещей, отвечает в зависимости от места, переопределяя `tooltip_at(x, y)`, и сообщает, где среди них
находится клавиатура, через `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Клавиши в подсказке

Простая строка показывается как есть, вместе с тильдами, так что путь никогда не нужно экранировать. Чтобы выделить
клавишу цветом `key` подсказки, соберите текст через `with_keys`, который делает из него `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Свойства

| У любого виджета | Что это |
|---|---|
| `tooltip` | Что показывает задержанная на нём мышь; `""` — ничего. |
| `tooltip_passes` | Позволяет ли он, не имея своей подсказки, ответить предкам. `False` у полосы прокрутки списка. |
| `tooltip_at(x, y)` | Подсказка в точке в его собственных координатах: `tooltip`, если метод не переопределён. |
| `tooltip_anchor()` | Где в нём клавиатура, для Shift+F11: каретка, иначе угол. |

| У приложения | Что это |
|---|---|
| `tooltip_delay` | Сколько миллисекунд указатель должен стоять, прежде чем появится окошко. |
| `show_focus_tooltip()` | Показывает подсказку клавиатуры сейчас; `False`, если её нет. |

У самого виджета `Tooltip` есть `text` (строка на каждый `\n`) и `anchor` — ячейка указателя. Он располагается на
ячейку ниже и правее якоря, либо левее или выше его, если иначе вышел бы за край, и переносит строки шире экрана. Его
часть `::key` раскрашивает клавиши, названные в `Markup`.

## См. также

- [`Tooltip` в справочнике по библиотеке](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md) — окошко, которое исчезает само
- [Widget](widget.md), где объявлен `tooltip`
