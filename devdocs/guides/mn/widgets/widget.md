<!-- source: c7cb46934b2d -->
# Widget

navkit-ийн үндсэн класс, дэлгэцэн дээрх бүх зүйл үүнээс бүрдэнэ: эцэг дотроо байрлах тэгш өнцөгт, хүүхдүүдтэй, загварын хүснэгтээс авсан загвартай, мөн өөрийгөө зурдаг `render`-тэй. Өөрийн виджет бол төлөвөө `reactive` талбар болгон зарлаж, тэдгээрийг зурдаг дэд класс юм; аль нэгийг нь өөрчилсөн бүхэн түүнийг дахин зурна.

![Өөрийн виджетээр зурсан гурван түвшний хэмжүүр: CPU, Memory ба Disk](../../en/widgets/shots/widget.svg)

## Тэмдэглэгээнд

Үндэс (root) нь үндсэн классгүй баримт (`Name:`) `Widget`-ээс удамшина. Тэмдэглэгээ виджетийг бусад виджетээс бүтээдэг; өөрийгөө зурдаг виджет үүнийг гараар бичсэн хагасынхаа `render`-д хийнэ.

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

## Python-д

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

Энгийн `Widget` дэд класс зөвхөн үндсэн классын түлхүүр үгсийг (геометр, `parent`, `inline_style`) авна: өөрийн реактив талбаруудад нь объект үүссэний дараа утга оноогдоно. Тэмдэглэгээний компонент болон [Control](control.md) өөрийнхөө талбаруудыг ч түлхүүр үгээр авна. Энгийн `Widget` хүүхдүүдээ, аль нэг тал нь холбогдоогүй бол, өөрийн хэмжээнд багтаан байрлуулна: `pin_rect` дөрвөн талыг бүгдийг нь холбоно.

Загварын хүснэгт шинэ классыг нэрээр нь, түүний хэсгүүдийг `::`-ийн дараа загварчилна:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Текстийг хэзээ ч нүд нүдээр биш, `draw_text` эсвэл `draw_runs`-ээр зурна, ингэснээр Еврей болон Араб текст зөв дараалалтай гарна.

## Дэд класс юуг ашигладаг

| Нэр | Юу вэ |
|---|---|
| `x`, `y`, `width`, `height` | Эцэг доторх байр. Тогтоохын тулд холбоно (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`). |
| `visible` | Түүнийг болон хүүхдүүдийг нь зурж, хүрэх эсэх. |
| `can_focus` | Гарыг авах эсэх; `focus()` гарыг өгнө. |
| `tooltip` | Хулгана түүн дээр тогтоход харагдах зүйл; хэд хэдэн зүйл зурдаг виджетэд `tooltip_at(x, y)`. |
| `inline_style`, `merge_style()` | Хүснэгтийнхийн дээр тавигдах өөрийн тодорхойлолтууд. `style` хоёулангаас нь тооцоологдоно. |
| `parts`, `part_style(name, **states)` | Өөр өөрийн харагдах байдлаар зурагддаг хэсгүүд, мөн тус бүр нэг төлөвт хэрхэн харагдах. |
| `default_height` | Өндөр өгөгдөөгүй үеийн өндөр. |
| `render(surface)` | Өөрийн координатад түүнийг зурна. |
| `mounted()`, `unmounting()` | Амьд модонд нэгдэх ба түүнээс гарах үе: эффект болон таймерууд энд эхэлж, зогсоно. |
| `on_key`, `on_mouse_click`, `on_<event>` | Боловсруулагчид, бүгд `async`; `True` нь боловсруулсан гэсэн үг. |
| `keys` | Товчны хүснэгт, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Түүний хүүхдүүд. |
| `emit(event)` | Үйл явдлыг түүнд болон өвгүүдэд нь илгээнэ. |

## Мөн үзнэ үү

- [Сангийн лавлах дахь `Widget`](../../../reference/navkit/widget.md#widget)
- [Control](control.md), харилцах цонхонд фокус авч чадах бүх зүйлийн үндсэн класс
- [Python-оос виджет ашиглах](../11-widgets-from-python.md) ба [Загварын хүснэгт](../06-stylesheets.md)
