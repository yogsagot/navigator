<!-- source: c7cb46934b2d -->
# Widget

Синфи асосии navkit, ки ҳар чизи дар экран буда аз он аст: росткунҷа дар волидаш, бо фарзандон, услуб аз ҷадвали
услубҳо ва `render`, ки онро мекашад. Виҷети худи шумо зерсинфест, ки ҳолаташро ҳамчун майдонҳои `reactive` эълон
мекунад ва онҳоро мекашад; ҳар чизе, ки яке аз онҳоро тағйир диҳад, онро аз нав мекашад.

![Се ченаки сатҳ, ки виҷети худашон кашидааст: CPU, Memory ва Disk](../../en/widgets/shots/widget.svg)

## Дар нишонагузорӣ

Ҳуҷҷате, ки решааш синфи асосӣ надорад, `Name:`, аз `Widget` меросгирӣ мекунад. Нишонагузорӣ виҷетро аз виҷетҳои
дигар месозад; виҷете, ки худро мекашад, инро дар `render`-и нимаи дастнависаш мекунад.

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## Дар Python

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

Зерсинфи оддии `Widget` танҳо аргументҳои калидии синфи асосиро мегирад (геометрия, `parent`, `inline_style`):
майдонҳои реактивии худаш пас аз сохта шуданаш таъин карда мешаванд. Компоненти нишонагузорӣ ва
[Control](control.md) майдонҳои худро низ ҳамчун аргументҳои калидӣ мегиранд. `Widget`-и оддӣ фарзандонашро ба
андозаи худаш ҷойгир мекунад, агар тарафе пайваст нашуда бошад: `pin_rect` ҳар чорашро пайваст мекунад.

Ҷадвали услубҳо синфи навро аз рӯи номаш ва қисмҳояшро пас аз `::` услуб медиҳад:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Матн бо `draw_text` ё `draw_runs` кашида мешавад, ҳеҷ гоҳ ҳуҷайра ба ҳуҷайра, то ибрӣ ва арабӣ бо тартиби дуруст
бароянд.

## Зерсинф аз чӣ истифода мебарад

| Ном | Чист |
|---|---|
| `x`, `y`, `width`, `height` | Ҷойи он дар волид. Барои нигоҳ доштанашон онҳоро пайваст кунед (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`). |
| `visible` | Оё он ва фарзандонаш кашида мешаванд ва ба онҳо расидан мумкин аст. |
| `can_focus` | Оё он клавиатураро мегирад; `focus()` онро медиҳад. |
| `tooltip` | Он чи муши бар болояш қароргирифта нишон медиҳад; `tooltip_at(x, y)` барои виҷете, ки якчанд чизро мекашад. |
| `inline_style`, `merge_style()` | Эълонҳои худаш, болои эълонҳои ҷадвали услубҳо. `style` аз ҳардуи онҳо ҳисоб карда мешавад. |
| `parts`, `part_style(name, **states)` | Қисмҳое, ки он бо намуди худашон мекашад, ва ҳар кадом дар ҳолате чӣ гуна менамояд. |
| `default_height` | Баландии он, вақте ки дода нашудааст. |
| `render(surface)` | Онро дар координатаҳои худаш мекашад. |
| `mounted()`, `unmounting()` | Вақте ки он ба дарахти зинда ҳамроҳ мешавад ва аз он мебарояд: эффектҳо ва таймерҳо дар ин ҷо оғоз ва қатъ мешаванд. |
| `on_key`, `on_mouse_click`, `on_<event>` | Коркардкунандаҳо, ҳама `async`; `True` яъне коркард шуд. |
| `keys` | Ҷадвали тугмаҳо, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Фарзандони он. |
| `emit(event)` | Ҳодисаро ба худ ва ба аҷдодонаш мефиристад. |

## Инчунин нигаред

- [`Widget` дар маълумотномаи китобхона](../../../reference/navkit/widget.md#widget)
- [Control](control.md), асоси ҳар чизе, ки равзанаи гуфтугӯ метавонад ба он фокус диҳад
- [Виҷетҳо аз Python](../11-widgets-from-python.md) ва [Ҷадвалҳои услубҳо](../06-stylesheets.md)
