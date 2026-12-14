<!-- source: c7cb46934b2d -->
# Widget

navkit ning asosiy sinfi, ekrandagi hamma narsa shu sinfdan: ota-vidjetdagi toʻrtburchak, bola vidjetlari, uslublar
jadvalidan olingan uslubi va uni chizadigan `render` bilan. Oʻzingizning vidjetingiz holatini `reactive` maydonlar
sifatida eʼlon qiladigan va ularni chizadigan quyi sinf; ulardan birini oʻzgartiradigan har qanday narsa uni qayta
chizadi.

![Oʻz vidjeti chizgan uchta daraja oʻlchagichi: CPU, Memory va Disk](../../en/widgets/shots/widget.svg)

## Belgilashda

Ildizida asosiy sinf yoʻq hujjat, `Name:`, `Widget` dan hosil boʻladi. Belgilash vidjetni boshqa vidjetlardan quradi;
oʻzini oʻzi chizadigan vidjet buni qoʻlda yozilgan yarmidagi `render` da qiladi.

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

## Python da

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

Oddiy `Widget` quyi sinfi faqat asosiy sinfning kalit soʻzli argumentlarini oladi (geometriya, `parent`,
`inline_style`): uning oʻz reaktiv maydonlariga u yaratilgandan keyin qiymat beriladi. Belgilash komponenti va
[Control](control.md) oʻz xususiyatlarini ham kalit soʻzli argument sifatida oladi. Oddiy `Widget`, biror tomoni
bogʻlanmagan boʻlsa, bola vidjetlarini oʻz oʻlchamiga joylashtiradi: `pin_rect` toʻrttasini ham bogʻlaydi.

Uslublar jadvali yangi sinfni nomi boʻyicha, uning qismlarini esa `::` dan keyin uslublaydi:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Matn hech qachon katakma-katak emas, `draw_text` yoki `draw_runs` bilan chiziladi, shunda ibroniy va arab matni
toʻgʻri tartibda chiqadi.

## Quyi sinf nimadan foydalanadi

| Nom | Nima u |
|---|---|
| `x`, `y`, `width`, `height` | Uning ota-vidjetdagi joyi. Saqlab qolish uchun ularni bogʻlang (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`). |
| `visible` | U va uning bola vidjetlari chiziladimi va ularga yetib boriladimi. |
| `can_focus` | U klaviaturani oladimi; `focus()` uni beradi. |
| `tooltip` | Sichqoncha uning ustida toʻxtab turganda koʻrsatiladigan narsa; bir nechta narsani chizadigan vidjet uchun `tooltip_at(x, y)`. |
| `inline_style`, `merge_style()` | Uning oʻz eʼlonlari, uslublar jadvalidagilar ustidan. `style` ikkalasidan hisoblanadi. |
| `parts`, `part_style(name, **states)` | U oʻz koʻrinishida chizadigan qismlar va har biri biror holatda qanday koʻrinishi. |
| `default_height` | Balandlik berilmaganda uning balandligi. |
| `render(surface)` | Uni oʻz koordinatalarida chizadi. |
| `mounted()`, `unmounting()` | U jonli daraxtga qoʻshilganda va undan chiqqanda: effektlar va taymerlar shu yerda boshlanadi va toʻxtaydi. |
| `on_key`, `on_mouse_click`, `on_<event>` | Ishlovchilar, hammasi `async`; `True` qayta ishlangan degani. |
| `keys` | Tugmalar jadvali, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Uning bola vidjetlari. |
| `emit(event)` | Hodisani unga va uning ajdodlariga koʻtaradi. |

## Shuningdek qarang

- [`Widget` kutubxona maʼlumotnomasida](../../../reference/navkit/widget.md#widget)
- [Control](control.md), muloqot oynasi fokus bera oladigan hamma narsaning asosi
- [Python dan vidjetlar](../11-widgets-from-python.md) va [Uslublar jadvallari](../06-stylesheets.md)
