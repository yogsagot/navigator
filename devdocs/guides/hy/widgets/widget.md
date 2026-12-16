<!-- source: c7cb46934b2d -->
# Widget

navkit-ի բազային դասը, որը էկրանի վրա ամեն ինչ է․ ուղղանկյուն իր ծնողի մեջ՝ զավակներով, ոճերի աղյուսակից եկող ոճով և այն նկարող `render`-ով։ Ձեր սեփական վիջեթը ենթադաս է, որը իր վիճակը հայտարարում է որպես `reactive` դաշտեր և նկարում դրանք․ այն ամենը, ինչ փոխում է դրանցից մեկը, վերանկարում է այն։

![Երեք մակարդակաչափ, որոնք նկարել է իրենց սեփական վիջեթը՝ CPU, Memory և Disk](../../en/widgets/shots/widget.svg)

## Նշագրման մեջ

Փաստաթուղթը, որի արմատը բազա չունի՝ `Name:`, ժառանգում է `Widget`-ից։ Նշագրումը վիջեթը կառուցում է ուրիշներից, իսկ ինքն իրեն նկարող վիջեթը դա անում է իր ձեռքով գրված կեսի `render`-ում։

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

## Python-ում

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

Պարզ `Widget` ենթադասն ընդունում է միայն բազայի անվանված արգումենտները (երկրաչափություն, `parent`, `inline_style`)․ նրա սեփական ռեակտիվ դաշտերը վերագրվում են այն ստեղծելուց հետո։ Նշագրման բաղադրիչը, ինչպես նաև [Control](control.md)-ը, իրենցն էլ են ընդունում որպես անվանված արգումենտներ։ Պարզ `Widget`-ը իր զավակներին դասավորում է իր սեփական չափի մեջ, եթե կողմերից մեկը կապված չէ․ `pin_rect`-ը կապում է բոլոր չորսը։

Ոճերի աղյուսակը նոր դասին ոճ է տալիս նրա անունով, իսկ նրա մասերին՝ `::`-ից հետո․

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Տեքստը նկարվում է `draw_text`-ով կամ `draw_runs`-ով, երբեք բջիջ առ բջիջ, որպեսզի եբրայերենը և արաբերենը ճիշտ հերթականությամբ ստացվեն։

## Ինչ է օգտագործում ենթադասը

| Անուն | Ինչ է այն |
|---|---|
| `x`, `y`, `width`, `height` | Նրա տեղը ծնողի մեջ։ Կապեք դրանք (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`)՝ պահպանելու համար։ |
| `visible` | Արդյոք այն և նրա զավակները նկարվում են և հասանելի են։ |
| `can_focus` | Արդյոք այն վերցնում է ստեղնաշարը․ `focus()`-ը այն տալիս է նրան։ |
| `tooltip` | Ինչ է ցույց տալիս նրա վրա կանգնած մկնիկը․ `tooltip_at(x, y)`՝ մի քանի բան նկարող վիջեթի համար։ |
| `inline_style`, `merge_style()` | Նրա սեփական հայտարարությունները՝ աղյուսակինի վրայից։ `style`-ը հաշվարկվում է երկուսից։ |
| `parts`, `part_style(name, **states)` | Այն կտորները, որոնք նա նկարում է իրենց սեփական տեսքով, և թե ինչ տեսք ունի յուրաքանչյուրը տվյալ վիճակում։ |
| `default_height` | Նրա բարձրությունը, երբ այն տրված չէ։ |
| `render(surface)` | Նկարում է այն՝ իր սեփական կոորդինատներում։ |
| `mounted()`, `unmounting()` | Երբ այն միանում է կենդանի ծառին և լքում այն․ էֆեկտները և ժամանակաչափերը սկսվում և կանգնում են այստեղ։ |
| `on_key`, `on_mouse_click`, `on_<event>` | Մշակիչներ, բոլորը՝ `async`․ `True`-ն նշանակում է՝ մշակված է։ |
| `keys` | Ստեղների աղյուսակ՝ `{"ctrl+s": Save}`։ |
| `add(child)`, `remove(child)` | Նրա զավակները։ |
| `emit(event)` | Իրադարձությունն արձակում է իրեն և իր նախնիներին։ |

## Տե՛ս նաև

- [`Widget` գրադարանի տեղեկատուում](../../../reference/navkit/widget.md#widget)
- [Control](control.md)՝ այն ամենի բազան, ինչը երկխոսության պատուհանը կարող է ֆոկուսի մեջ վերցնել
- [Վիջեթները Python կոդից](../11-widgets-from-python.md) և [Ոճերի աղյուսակներ](../06-stylesheets.md)
