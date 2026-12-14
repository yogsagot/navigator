<!-- source: c7cb46934b2d -->
# Widget

Основна класа navkit-а, оно што је све на екрану: правоугаоник у родитељу, са децом, стилом из табеле стилова и
методом `render` која га исцртава. Сопствени виџет је поткласа која своје стање декларише као `reactive` поља и
исцртава их; све што неко од њих промени поново га исцртава.

![Три мерача нивоа које исцртава сопствени виџет: CPU, Memory и Disk](../../en/widgets/shots/widget.svg)

## У означавању

Документ чији корен нема основну класу, `Name:`, изводи се из `Widget`. Означавање гради виџет од других виџета;
онај који сам себе исцртава ради то у методи `render` своје ручно писане половине.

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

## У Python-у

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

Обична поткласа `Widget` прима само именоване аргументе основне класе (геометрију, `parent`, `inline_style`): њена
сопствена реактивна поља додељују се пошто је направљена. Компонента из означавања и [Control](control.md) примају и
своја као именоване аргументе. Обичан `Widget` распоређује своју децу у сопствену величину, осим ако је нека страна
везана: `pin_rect` везује све четири.

Табела стилова стилизује нову класу по њеном имену, а њене делове после `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Текст се исцртава помоћу `draw_text` или `draw_runs`, никада ћелију по ћелију, да би хебрејски и арапски изашли
правилним редом.

## Шта поткласа користи

| Име | Шта је |
|---|---|
| `x`, `y`, `width`, `height` | Његово место у родитељу. Вежите их (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) да бисте их задржали. |
| `visible` | Да ли се он и његова деца исцртавају и да ли до њих стиже унос. |
| `can_focus` | Да ли прима тастатуру; `focus()` му је даје. |
| `tooltip` | Шта приказује миш који мирује на њему; `tooltip_at(x, y)` за виџет који исцртава више ствари. |
| `inline_style`, `merge_style()` | Његове сопствене декларације, изнад оних из табеле стилова. `style` се израчунава из обојег. |
| `parts`, `part_style(name, **states)` | Делови које исцртава у сопственом изгледу и како сваки изгледа у неком стању. |
| `default_height` | Његова висина када није задата. |
| `render(surface)` | Исцртава га, у сопственим координатама. |
| `mounted()`, `unmounting()` | Када се прикључује живом стаблу и када га напушта: ефекти и тајмери овде почињу и престају. |
| `on_key`, `on_mouse_click`, `on_<event>` | Руковаоци, сви `async`; `True` значи обрађено. |
| `keys` | Табела тастера, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Његова деца. |
| `emit(event)` | Подиже догађај ка њему и његовим прецима. |

## Видети такође

- [`Widget` у референтном приручнику библиотеке](../../../reference/navkit/widget.md#widget)
- [Control](control.md), основа свега што у дијалогу може да прими фокус
- [Виџети из Python-а](../11-widgets-from-python.md) и [Табеле стилова](../06-stylesheets.md)
