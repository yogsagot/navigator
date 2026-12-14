<!-- source: c7cb46934b2d -->
# Widget

navkit-in baza sinfi, ekrandakı hər şey odur: valideynindəki düzbucaqlı, uşaq elementləri, üslub cədvəlindən gələn
üslubu və onu çəkən `render` ilə. Öz vidcetiniz vəziyyətini `reactive` sahələr kimi elan edən və onları çəkən alt
sinifdir; onlardan birini dəyişən hər şey onu yenidən çəkir.

![Öz vidceti ilə çəkilmiş üç səviyyə göstəricisi: CPU, Memory və Disk](../../en/widgets/shots/widget.svg)

## Nişanlamada

Kökünün bazası olmayan sənəd, `Name:`, `Widget`-dən törəyir. Nişanlama vidceti başqalarından qurur; özünü çəkən
vidcet bunu əl ilə yazılmış yarısının `render`-ində edir.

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

## Python-da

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

Adi `Widget` alt sinfi yalnız bazanın açar sözlü arqumentlərini (həndəsə, `parent`, `inline_style`) qəbul edir: öz
reaktiv sahələri o yaradıldıqdan sonra mənimsədilir. Nişanlama komponenti və [Control](control.md) öz xassələrini də
açar sözlü arqumentlər kimi qəbul edir. Adi `Widget` uşaq elementlərini, tərəfi bağlanmayıbsa, öz ölçüsünə
yerləşdirir: `pin_rect` dörd tərəfin hamısını bağlayır.

Üslub cədvəli yeni sinfə adı ilə, hissələrinə isə `::`-dan sonra üslub verir:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Mətn `draw_text` və ya `draw_runs` ilə çəkilir, heç vaxt xana-xana yox: belə olduqda ivrit və ərəb mətni düzgün
sırada çıxır.

## Alt sinfin nədən istifadə etdiyi

| Ad | Nədir |
|---|---|
| `x`, `y`, `width`, `height` | Valideynindəki yeri. Saxlamaq üçün onları bağlayın (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`). |
| `visible` | Onun və uşaq elementlərinin çəkilib-çəkilmədiyi və onlara çatılıb-çatılmadığı. |
| `can_focus` | Klaviaturanı götürüb-götürmədiyi; `focus()` onu verir. |
| `tooltip` | Siçan onun üzərində dayandıqda göstərilən; bir neçə şey çəkən vidcet üçün `tooltip_at(x, y)`. |
| `inline_style`, `merge_style()` | Öz bəyannamələri, üslub cədvəlininkilərin üzərində. `style` hər ikisindən hesablanır. |
| `parts`, `part_style(name, **states)` | Öz görünüşü ilə çəkdiyi parçalar və hər birinin müəyyən vəziyyətdə necə göründüyü. |
| `default_height` | Hündürlük verilmədikdə onun hündürlüyü. |
| `render(surface)` | Onu öz koordinatlarında çəkir. |
| `mounted()`, `unmounting()` | Canlı ağaca qoşulduğu və ondan ayrıldığı an: effektlər və taymerlər burada başlayır və dayanır. |
| `on_key`, `on_mouse_click`, `on_<event>` | Emaledicilər, hamısı `async`; `True` emal olundu deməkdir. |
| `keys` | Düymə cədvəli, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Onun uşaq elementləri. |
| `emit(event)` | Hadisəni ona və əcdadlarına qaldırır. |

## Həmçinin baxın

- [`Widget` kitabxana arayışında](../../../reference/navkit/widget.md#widget)
- [Control](control.md), dialoqun fokuslaya bildiyi hər şeyin bazası
- [Python-dan vidcetlər](../11-widgets-from-python.md) və [Üslub cədvəlləri](../06-stylesheets.md)
