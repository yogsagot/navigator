<!-- source: c7cb46934b2d -->
# Widget

navkit-тің базалық класы, экрандағы барлық нәрсе осы класс: ата-ана виджеттің ішіндегі тіктөртбұрыш, еншілес виджеттерімен, стильдер кестесінен алынған стилімен және оны сызатын `render` әдісімен. Өз виджетіңіз -- өз күйін `reactive` өрістері ретінде жариялайтын және оларды сызатын ішкі класс; солардың бірін өзгертетін кез келген нәрсе оны қайта сыздырады.

![Өз виджеті сызған үш деңгей өлшеуіші: CPU, Memory және Disk](../../en/widgets/shots/widget.svg)

## Белгілеуде

Түбірінде базалық класы жоқ құжат (`Name:`) `Widget`-тен туындайды. Белгілеу виджетті басқа виджеттерден құрайды; өзін өзі сызатын виджет мұны қолмен жазылған жартысындағы `render` әдісінде істейді.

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

## Python-да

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

Қарапайым `Widget` ішкі класы тек базалық кластың кілттік аргументтерін (геометрия, `parent`, `inline_style`) алады: оның өз реактивті өрістері ол жасалғаннан кейін меншіктеледі. Белгілеу компоненті және [Control](control.md) өз қасиеттерін де кілттік аргументтер ретінде алады. Қарапайым `Widget` еншілес виджеттерін, егер жағы байланбаған болса, өз өлшеміне орналастырады: `pin_rect` төртеуін де байлайды.

Стильдер кестесі жаңа класты оның атауы бойынша, ал оның бөліктерін `::` белгісінен кейін стильдейді:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Мәтін `draw_text` немесе `draw_runs` арқылы сызылады, ешқашан ұяшықпа-ұяшық емес, сонда иврит пен араб мәтіні дұрыс ретпен шығады.

## Ішкі класс нені пайдаланады

| Атауы | Бұл не |
|---|---|
| `x`, `y`, `width`, `height` | Оның ата-ана виджеттегі орны. Оларды сақтау үшін байлаңыз (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`). |
| `visible` | Ол және оның еншілес виджеттері сызыла ма және оларға жетуге бола ма. |
| `can_focus` | Ол пернетақтаны ала ма; `focus()` оны береді. |
| `tooltip` | Тінтуір оның үстінде тоқтағанда көрсетілетін нәрсе; бірнеше нәрсе сызатын виджет үшін `tooltip_at(x, y)`. |
| `inline_style`, `merge_style()` | Оның стильдер кестесіндегілердің үстінен жазылатын өз жариялаулары. `style` екеуінен есептеледі. |
| `parts`, `part_style(name, **states)` | Ол өз түрімен сызатын бөліктер және әрқайсысы белгілі бір күйде қалай көрінетіні. |
| `default_height` | Биіктігі берілмегендегі оның биіктігі. |
| `render(surface)` | Оны өз координаттарында сызады. |
| `mounted()`, `unmounting()` | Ол жұмыс істеп тұрған ағашқа қосылғанда және одан шыққанда: эффектілер мен таймерлер осында басталады және тоқтайды. |
| `on_key`, `on_mouse_click`, `on_<event>` | Өңдеуіштер, барлығы `async`; `True` өңделді дегенді білдіреді. |
| `keys` | Пернелер кестесі, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Оның еншілес виджеттері. |
| `emit(event)` | Оқиғаны оған және оның ата-ана виджеттеріне жібереді. |

## Сондай-ақ қараңыз

- [`Widget` кітапхана анықтамалығында](../../../reference/navkit/widget.md#widget)
- [Control](control.md), диалог терезесі фокус бере алатын барлық нәрсенің базасы
- [Python-нан виджеттер](../11-widgets-from-python.md) және [Стильдер кестелері](../06-stylesheets.md)
