<!-- source: 9c2100ae9b4a -->
# Tooltip

Скрынка, у якой паказваецца `tooltip` віджэта: navkit выводзіць яе побач з паказальнікам мышы, калі мыш затрымалася на віджэце, які мае падказку, і прыбірае пры наступным уводзе. Shift+F11 паказвае падказку таго месца, дзе знаходзіцца клавіятура, — для тэрмінала, які не паведамляе пра затрыманы паказальнік, і для тых, хто не цягнецца па мыш. Тэкст даяце вы; скрынку робіць праграма.

![Дыялог з другім сцяжком у фокусе і яго падказкай пад ім](../../en/widgets/shots/tooltip.svg)

## У разметцы

`tooltip` — уласцівасць кожнага віджэта, таму гэта адзін радок усюды, дзе віджэт абвешчаны:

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

Кластар прымае па адной падказцы на пункт (`tooltips`); пункт без падказкі паказвае ўласны `tooltip` кластара. Віджэт без падказкі паказвае тое, што кажа бліжэйшы продак, які яе мае.

## У Python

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

На малюнку — Shift+F11, націснутая на другім сцяжку: `app.show_focus_tooltip()` робіць тое ж з кода. Віджэт, які малюе некалькі рэчаў, адказвае па месцы, перавызначаючы `tooltip_at(x, y)`, і кажа, дзе сярод іх клавіятура, праз `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Клавішы ў падказцы

Звычайны радок паказваецца як ёсць, разам з тыльдамі, так што шлях ніколі не трэба экранаваць. Каб вылучыць клавішу колерам `key` падказкі, складзіце тэкст праз `with_keys`, які робіць яго `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Уласцівасці

| У любога віджэта | Што гэта |
|---|---|
| `tooltip` | Што паказвае мыш, затрыманая на ім; `""` — нічога. |
| `tooltip_passes` | Ці дае ён адказаць продкам, калі ўласнай падказкі няма. `False` у паласы пракруткі спіса. |
| `tooltip_at(x, y)` | Падказка ў пункце ў яго ўласных каардынатах: `tooltip`, калі не перавызначана. |
| `tooltip_anchor()` | Дзе ў ім клавіятура, для Shift+F11: тэкставы курсор, інакш кут. |

| У праграмы | Што гэта |
|---|---|
| `tooltip_delay` | Колькі мілісекунд паказальнік павінен затрымацца, перш чым з'явіцца скрынка. |
| `show_focus_tooltip()` | Паказвае падказку клавіятуры зараз; `False`, калі яе няма. |

Сам віджэт `Tooltip` мае `text` (радкі праз `\n`) і `anchor` — клетку паказальніка. Ён размяшчаецца на клетку ніжэй і правей за якар або левей ці вышэй за яго, калі інакш выйшаў бы за край, і пераносіць радкі, шырэйшыя за экран. Яго частка `::key` афарбоўвае клавішы, названыя ў `Markup`.

## Глядзіце таксама

- [`Tooltip` у даведніку па бібліятэцы](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md) — скрынка, якая знікае сама
- [Widget](widget.md), дзе абвешчаны `tooltip`
