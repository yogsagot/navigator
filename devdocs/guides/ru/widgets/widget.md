<!-- source: c7cb46934b2d -->
# Widget

Базовый класс navkit, которым является всё на экране: прямоугольник в родителе, с дочерними элементами, стилем из
таблицы стилей и методом `render`, который его рисует. Собственный виджет — это подкласс, который объявляет своё
состояние полями `reactive` и рисует их; всё, что меняет одно из них, вызывает перерисовку.

![Три индикатора уровня, нарисованные собственным виджетом: CPU, Memory и Disk](../../en/widgets/shots/widget.svg)

## В разметке

Документ, у корня которого нет базового класса, `Name:`, наследует от `Widget`. Разметка строит виджет из других;
виджет, который рисует себя сам, делает это в `render` написанной вручную половины.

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

## На Python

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

Простой подкласс `Widget` принимает только ключевые аргументы базового класса (геометрию, `parent`, `inline_style`):
его собственные реактивные поля присваиваются после создания. Компонент разметки и [Control](control.md) принимают
свои тоже как ключевые аргументы. Простой `Widget` раскладывает свои дочерние элементы по собственному размеру, если
сторона не привязана: `pin_rect` привязывает все четыре.

Таблица стилей оформляет новый класс по его имени, а его части — после `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Текст рисуется через `draw_text` или `draw_runs`, никогда не по ячейке за раз, чтобы иврит и арабский выходили в
правильном порядке.

## Что использует подкласс

| Имя | Что это |
|---|---|
| `x`, `y`, `width`, `height` | Его место в родителе. Привяжите их (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`), чтобы сохранить. |
| `visible` | Рисуются ли он и его дочерние элементы и доходят ли до них события. |
| `can_focus` | Получает ли он клавиатуру; `focus()` передаёт её ему. |
| `tooltip` | Что показывает задержанная на нём мышь; `tooltip_at(x, y)` — для виджета, который рисует несколько вещей. |
| `inline_style`, `merge_style()` | Его собственные объявления поверх таблицы стилей. `style` вычисляется из обоих. |
| `parts`, `part_style(name, **states)` | Части, которые он рисует со своим оформлением, и как каждая выглядит в каком-либо состоянии. |
| `default_height` | Его высота, когда она не задана. |
| `render(surface)` | Рисует его, в его собственных координатах. |
| `mounted()`, `unmounting()` | Когда он входит в живое дерево и покидает его: здесь запускаются и останавливаются эффекты и таймеры. |
| `on_key`, `on_mouse_click`, `on_<event>` | Обработчики, все `async`; `True` означает «обработано». |
| `keys` | Таблица клавиш, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Его дочерние элементы. |
| `emit(event)` | Выпускает событие к нему и его предкам. |

## См. также

- [`Widget` в справочнике по библиотеке](../../../reference/navkit/widget.md#widget)
- [Control](control.md) — база всего, что может получить фокус в диалоге
- [Виджеты из Python](../11-widgets-from-python.md) и [Таблицы стилей](../06-stylesheets.md)
