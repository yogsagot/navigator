<!-- source: c7cb46934b2d -->
# Widget

Базовий клас navkit, яким є все на екрані: прямокутник у батьківському віджеті, з дочірніми елементами, стилем із таблиці стилів і методом `render`, що його малює. Власний віджет — це підклас, який оголошує свій стан як поля `reactive` і малює їх; будь-яка зміна такого поля його перемальовує.

![Три індикатори рівня, намальовані власним віджетом: CPU, Memory і Disk](../../en/widgets/shots/widget.svg)

## У розмітці

Документ, корінь якого не має базового класу (`Name:`), походить від `Widget`. Розмітка будує віджет з інших віджетів; той, що малює себе сам, робить це в `render` своєї написаної вручну половини.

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

Звичайний підклас `Widget` приймає лише ключові аргументи базового класу (геометрію, `parent`, `inline_style`): його власні реактивні поля присвоюються після створення. Компонент розмітки, як і [Control](control.md), приймає й свої як ключові аргументи. Звичайний `Widget` розміщує дочірні елементи у свій власний розмір, якщо якийсь бік не прив'язано: `pin_rect` прив'язує всі чотири.

Таблиця стилів стилізує новий клас за його назвою, а його частини — після `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Текст малюється через `draw_text` або `draw_runs`, ніколи не по клітинці, щоб іврит і арабська виходили в правильному порядку.

## Чим користується підклас

| Назва | Що це |
|---|---|
| `x`, `y`, `width`, `height` | Його місце в батьківському віджеті. Прив'яжіть їх (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`), щоб зберегти. |
| `visible` | Чи малюються він і його дочірні елементи і чи досяжні вони. |
| `can_focus` | Чи бере він клавіатуру; `focus()` віддає її йому. |
| `tooltip` | Що показує миша, затримана над ним; `tooltip_at(x, y)` — для віджета, що малює кілька речей. |
| `inline_style`, `merge_style()` | Його власні оголошення, поверх оголошень таблиці. `style` обчислюється з обох. |
| `parts`, `part_style(name, **states)` | Частини, які він малює з власним виглядом, і як кожна виглядає в певному стані. |
| `default_height` | Його висота, коли її не задано. |
| `render(surface)` | Малює його у власних координатах. |
| `mounted()`, `unmounting()` | Коли він приєднується до живого дерева і полишає його: тут запускаються й зупиняються ефекти й таймери. |
| `on_key`, `on_mouse_click`, `on_<event>` | Обробники, усі `async`; `True` означає «оброблено». |
| `keys` | Таблиця клавіш, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Його дочірні елементи. |
| `emit(event)` | Надсилає подію йому та його предкам. |

## Див. також

- [`Widget` у довіднику бібліотеки](../../../reference/navkit/widget.md#widget)
- [Control](control.md) — основа всього, на що діалог може перевести фокус
- [Віджети з Python](../11-widgets-from-python.md) і [Таблиці стилів](../06-stylesheets.md)
