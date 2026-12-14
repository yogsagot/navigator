<!-- source: c7cb46934b2d -->
# Widget

Базовият клас на navkit, който е всичко на екрана: правоъгълник в родителя си, с дъщерни уиджети, стил от стиловия
лист и `render`, който го рисува. Собственият ви уиджет е подклас, който декларира състоянието си като полета
`reactive` и ги рисува; всичко, което промени някое от тях, го прерисува.

![Три индикатора за ниво, нарисувани от собствен уиджет: CPU, Memory и Disk](../../en/widgets/shots/widget.svg)

## В маркирането

Документ, чийто корен няма базов клас, `Name:`, произлиза от `Widget`. Маркирането изгражда уиджет от други уиджети;
уиджет, който рисува сам себе си, го прави в `render` на ръчно написаната си половина.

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

## В Python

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

Обикновен подклас на `Widget` приема само ключовите аргументи на базовия клас (геометрия, `parent`, `inline_style`):
собствените му реактивни полета се присвояват, след като е създаден. Компонент от маркиране, както и
[Control](control.md), приемат и своите като ключови аргументи. Обикновен `Widget` подрежда дъщерните си уиджети в
собствения си размер, освен ако някоя страна не е обвързана: `pin_rect` обвързва и четирите.

Стиловият лист оформя новия клас по името му, а частите му — след `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Текстът се рисува с `draw_text` или `draw_runs`, никога клетка по клетка, така че иврит и арабски излизат в правилния
ред.

## Какво използва подкласът

| Име | Какво е |
|---|---|
| `x`, `y`, `width`, `height` | Мястото му в родителя. Обвържете ги (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`), за да ги запазите. |
| `visible` | Дали той и дъщерните му уиджети се рисуват и са достъпни. |
| `can_focus` | Дали приема клавиатурата; `focus()` му я дава. |
| `tooltip` | Това, което показва мишката, спряла върху него; `tooltip_at(x, y)` за уиджет, който рисува няколко неща. |
| `inline_style`, `merge_style()` | Собствените му декларации, над тези на стиловия лист. `style` се изчислява от двете. |
| `parts`, `part_style(name, **states)` | Частите, които рисува със собствен вид, и как изглежда всяка в дадено състояние. |
| `default_height` | Височината му, когато не е зададена. |
| `render(surface)` | Рисува го, в собствените му координати. |
| `mounted()`, `unmounting()` | Кога влиза в живо дърво и кога го напуска: ефектите и таймерите започват и спират тук. |
| `on_key`, `on_mouse_click`, `on_<event>` | Обработчици, всички `async`; `True` означава обработено. |
| `keys` | Таблица с клавиши, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Дъщерните му уиджети. |
| `emit(event)` | Изпраща събитие към него и предшествениците му. |

## Вижте също

- [`Widget` в справочника на библиотеката](../../../reference/navkit/widget.md#widget)
- [Control](control.md), основата на всичко, на което диалоговият прозорец може да даде фокуса
- [Уиджети от Python](../11-widgets-from-python.md) и [Стилови листове](../06-stylesheets.md)
