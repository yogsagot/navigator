<!-- source: c7cb46934b2d -->
# Widget

navkit'тин негизги классы, экрандагы бардык нерсе ушул: ата-энесинин ичиндеги тик бурчтук, балдары, стилдер
таблицасынан алынган стили жана аны тарткан `render`'и бар. Өзүңүздүн виджетиңиз — бул абалын `reactive` талаалары
катары жарыялап, аларды тарткан туунду класс; алардын бирин өзгөрткөн ар бир нерсе аны кайра тартат.

![Өз виджети тарткан үч деңгээл көрсөткүчү: CPU, Memory жана Disk](../../en/widgets/shots/widget.svg)

## Белгилөөдө

Тамырынын негизи жок документ, `Name:`, `Widget`'тен туундайт. Белгилөө виджетти башкалардан курат; өзүн өзү тарткан
виджет муну кол менен жазылган жарымындагы `render`'де кылат.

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

## Python'до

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

Жөнөкөй `Widget` туунду классы негизги класстын ачкыч сөздөрүн гана алат (геометрия, `parent`, `inline_style`): анын өз
реактивдүү талааларына ал түзүлгөндөн кийин маани ыйгарылат. Белгилөө компоненти жана [Control](control.md) өздөрүнүкүн
да ачкыч сөз аргументтери катары алышат. Жөнөкөй `Widget` бир жагы байланыштырылбаса, балдарын өз өлчөмүнө жайгаштырат:
`pin_rect` төртөөнү тең байланыштырат.

Стилдер таблицасы жаңы классты анын аты менен, ал эми анын бөлүктөрүн `::`'дан кийин стилдейт:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Текст `draw_text` же `draw_runs` менен тартылат, эч качан бир уячадан эмес, ошондо иврит жана араб тексти туура тартипте
чыгат.

## Туунду класс эмнени колдонот

| Аты | Эмне |
|---|---|
| `x`, `y`, `width`, `height` | Анын ата-энесиндеги орду. Аларды сактоо үчүн байланыштырыңыз (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`). |
| `visible` | Ал жана анын балдары тартылабы жана аларга жетүүгө болобу. |
| `can_focus` | Ал клавиатураны алабы; `focus()` аны берет. |
| `tooltip` | Чычкан анын үстүндө токтогондо көрсөтүлүүчү нерсе; бир нече нерсе тарткан виджет үчүн `tooltip_at(x, y)`. |
| `inline_style`, `merge_style()` | Анын өз жарыялары, стилдер таблицасыныкынын үстүнөн. `style` экөөнөн тең эсептелет. |
| `parts`, `part_style(name, **states)` | Ал өз көрүнүшү менен тарткан бөлүктөр жана ар бири кайсы абалда кандай көрүнөт. |
| `default_height` | Бийиктик берилбегендеги анын бийиктиги. |
| `render(surface)` | Аны өз координаттарында тартат. |
| `mounted()`, `unmounting()` | Ал жандуу даракка кошулганда жана андан чыкканда: эффекттер жана таймерлер ушул жерде башталып, токтойт. |
| `on_key`, `on_mouse_click`, `on_<event>` | Иштеткичтер, баары `async`; `True` иштетилди дегенди билдирет. |
| `keys` | Баскычтар таблицасы, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Анын балдары. |
| `emit(event)` | Окуяны ага жана анын ата-тектерине жөнөтөт. |

## Ошондой эле караңыз

- [`Widget` китепкананын маалымдамасында](../../../reference/navkit/widget.md#widget)
- диалог фокус бере ала турган бардык нерсенин негизи [Control](control.md)
- [Виджеттер Python'до](../11-widgets-from-python.md) жана [Стилдер таблицалары](../06-stylesheets.md)
