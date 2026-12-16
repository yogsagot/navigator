<!-- source: c7cb46934b2d -->
# Widget

Базавы клас navkit, якім з'яўляецца ўсё на экране: прамавугольнік у бацькоўскім віджэце, з даччынымі віджэтамі, стылем з табліцы стыляў і метадам `render`, які яго малюе. Уласны віджэт — гэта падклас, які абвяшчае свой стан палямі `reactive` і малюе іх; усё, што змяняе адно з іх, перамалёўвае віджэт.

![Тры індыкатары ўзроўню, намаляваныя ўласным віджэтам: CPU, Memory і Disk](../../en/widgets/shots/widget.svg)

## У разметцы

Дакумент, корань якога не мае базавага класа (`Name:`), выводзіцца ад `Widget`. Разметка будуе віджэт з іншых; віджэт, які малюе сябе сам, робіць гэта ў `render` сваёй напісанай уручную паловы.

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

## У Python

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

Звычайны падклас `Widget` прымае толькі ключавыя аргументы базавага класа (геаметрыю, `parent`, `inline_style`): яго ўласныя рэактыўныя палі прысвойваюцца пасля стварэння. Кампанент разметкі і [Control](control.md) прымаюць і свае як ключавыя аргументы. Звычайны `Widget` раскладвае даччыныя віджэты па сваім памеры, калі бок не прывязаны: `pin_rect` прывязвае ўсе чатыры.

Табліца стыляў стылізуе новы клас па яго імені, а яго часткі — пасля `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Тэкст малюецца праз `draw_text` або `draw_runs`, ніколі не па адной клетцы, каб іўрыт і арабская выходзілі ў правільным парадку.

## Чым карыстаецца падклас

| Імя | Што гэта |
|---|---|
| `x`, `y`, `width`, `height` | Яго месца ў бацькоўскім віджэце. Прывяжыце іх (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`), каб захаваць. |
| `visible` | Ці малююцца ён і яго даччыныя віджэты і ці даходзяць да іх падзеі. |
| `can_focus` | Ці бярэ ён клавіятуру; `focus()` аддае яе яму. |
| `tooltip` | Што паказвае мыш, затрыманая на ім; `tooltip_at(x, y)` — для віджэта, які малюе некалькі рэчаў. |
| `inline_style`, `merge_style()` | Яго ўласныя аб'явы, па-над аб'явамі табліцы стыляў. `style` вылічаецца з абодвух. |
| `parts`, `part_style(name, **states)` | Часткі, якія ён малюе ўласным выглядам, і як кожная выглядае ў пэўным стане. |
| `default_height` | Яго вышыня, калі яна не зададзена. |
| `render(surface)` | Малюе яго ў яго ўласных каардынатах. |
| `mounted()`, `unmounting()` | Калі ён далучаецца да жывога дрэва і пакідае яго: тут пачынаюцца і спыняюцца эфекты і таймеры. |
| `on_key`, `on_mouse_click`, `on_<event>` | Апрацоўшчыкі, усе `async`; `True` азначае, што падзея апрацавана. |
| `keys` | Табліца клавіш, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Яго даччыныя віджэты. |
| `emit(event)` | Адпраўляе падзею яму і яго продкам. |

## Глядзіце таксама

- [`Widget` у даведніку па бібліятэцы](../../../reference/navkit/widget.md#widget)
- [Control](control.md) — база ўсяго, што можа атрымаць фокус у дыялогу
- [Віджэты з Python](../11-widgets-from-python.md) і [Табліцы стыляў](../06-stylesheets.md)
