<!-- source: c7cb46934b2d -->
# Widget

Основната класа на navkit, што е сè на екранот: правоаголник во родителот, со деца, стил од листот со стилови и
`render` што го исцртува. Сопствен виџет е подкласа што ја декларира својата состојба како полиња `reactive` и ги
исцртува; сè што ќе промени некое од нив повторно го исцртува.

![Три мерачи на ниво исцртани од сопствен виџет: CPU, Memory и Disk](../../en/widgets/shots/widget.svg)

## Во јазикот за означување

Документ чиј корен нема основна класа, `Name:`, изведува од `Widget`. Јазикот за означување гради виџет од други
виџети; виџет што се исцртува сам го прави тоа во `render` на својата рачно напишана половина.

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

## Во Python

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

Обична подкласа на `Widget` ги зема само клучните зборови на основната класа (геометрија, `parent`, `inline_style`):
нејзините сопствени реактивни полиња се доделуваат откако ќе се направи. Компонента од јазикот за означување и
[Control](control.md) ги земаат и своите како клучни зборови. Обичен `Widget` ги распоредува своите деца во својата
големина, освен ако некоја страна е врзана: `pin_rect` ги врзува сите четири.

Листот со стилови ја стилизира новата класа по нејзиното име, а нејзините делови по `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Текстот се исцртува со `draw_text` или `draw_runs`, никогаш ќелија по ќелија, за хебрејскиот и арапскиот да излезат
по ред.

## Што користи подкласата

| Име | Што е |
|---|---|
| `x`, `y`, `width`, `height` | Неговото место во родителот. Врзете ги (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) за да ги задржите. |
| `visible` | Дали тој и неговите деца се исцртуваат и се достапни. |
| `can_focus` | Дали ја зема тастатурата; `focus()` му ја дава. |
| `tooltip` | Што покажува глушецот што мирува на него; `tooltip_at(x, y)` за виџет што исцртува повеќе работи. |
| `inline_style`, `merge_style()` | Неговите сопствени декларации, над оние на листот. `style` се пресметува од двете. |
| `parts`, `part_style(name, **states)` | Деловите што ги исцртува со сопствен изглед, и како изгледа секој во дадена состојба. |
| `default_height` | Неговата висина кога не е зададена. |
| `render(surface)` | Го исцртува, во неговите сопствени координати. |
| `mounted()`, `unmounting()` | Кога се приклучува на живо дрво и кога го напушта: ефектите и тајмерите тука почнуваат и запираат. |
| `on_key`, `on_mouse_click`, `on_<event>` | Ракувачи, сите `async`; `True` значи обработено. |
| `keys` | Табела на тастери, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Неговите деца. |
| `emit(event)` | Емитува настан до него и до неговите предци. |

## Видете исто така

- [`Widget` во референцата за библиотеката](../../../reference/navkit/widget.md#widget)
- [Control](control.md), основата на сè што дијалогот може да фокусира
- [Виџети од Python](../11-widgets-from-python.md) и [Листови со стилови](../06-stylesheets.md)
