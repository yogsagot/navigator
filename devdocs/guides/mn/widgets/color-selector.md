<!-- source: 54ae5f94b021 -->
# ColorSelector

PC-ийн арван зургаан өнгийн дөрөв дөрвөөр торлосон сүлжээ, тэдгээрийн нэг нь сонгогдсон: Turbo Vision-ий
`TColorSelector`. Түүний хамтрагч `ColorDisplay` сонгож буй өнгөөр текстийн жишээг харуулна. Navigator-ийн
*Сонголтууд > Өнгө* эдгээрээс бүтсэн.

![Урд талын ба дэвсгэрийн өнгө сонгогч, сонгосон хосоор бичсэн текстийн жишээтэй](../../en/widgets/shots/color-selector.svg)

## Тэмдэглэгээнд

`color` бол `COLORS` дахь индекс; `COLORS` нь атрибут байтын дарааллаар жагсаасан арван зургаан нэр. Хоёр сонгогчтой
холбогдсон `ColorDisplay` тэдгээр өөрчлөгдөхөд дагана:

```nml
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label

#: Pick a pair of colours.
ColoursDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colours"

    Label:
        x: 2
        y: 2
        width: 12
        text: "~F~oreground"
        link: fore

    ColorSelector:
        id: fore
        x: 2
        y: 3
        width: 12
        height: 4
        color: 14

    Label:
        x: 18
        y: 2
        width: 12
        text: "~B~ackground"
        link: back

    ColorSelector:
        id: back
        x: 18
        y: 3
        width: 12
        height: 4
        color: 1

    ColorDisplay:
        x: 2
        y: 8
        width: 28
        height: 1
        sample: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]], bg=COLOR_NAMES[COLORS[max(0, back.color)]])
```

## Python-д

<!-- shot: 42x16 -->
```python
from navkit.reactive import bind
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Colours", modal_width=36, modal_height=14)
    fore = ColorSelector(parent=dialog, x=2, y=3, width=12, height=4, color=COLORS.index("yellow"))
    back = ColorSelector(parent=dialog, x=18, y=3, width=12, height=4, color=COLORS.index("blue"))
    Label(parent=dialog, x=2, y=2, width=12, text="~F~oreground", link=fore)
    Label(parent=dialog, x=18, y=2, width=12, text="~B~ackground", link=back)
    sample = ColorDisplay(parent=dialog, x=2, y=8, width=28, height=1)
    sample.sample = bind(lambda _: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]],
                                          bg=COLOR_NAMES[COLORS[max(0, back.color)]]))
    return dialog
```

Сонгогч арван хоёр багана (гурван баганатай дөрвөн нүд) өргөн, дөрвөн мөр өндөр. `choose(index)` нь товч эсвэл
хулганаар дарах үйлдлийн хийдэг зүйл; дуудагчийн барьж буй өнгө арван зургаагийн аль нь ч биш үед `color` нь `-1`
бөгөөд тэр үед ямар ч нүд тэмдэглэгдэхгүй.

## Шинж чанарууд

| Виджет | Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Сонгосон өнгөний `COLORS` дахь индекс, эсвэл байхгүй бол `-1`. |
| `ColorDisplay` | `sample` | `Style()` | Жишээг зурах загвар. |
| `ColorDisplay` | `text` | `" Text "` | Харуулах текст, талбайг дагуулан давтагдана (орчуулагдана). |

Өнгийг нэрээр нь зурдаг тул `blue` нь терминал эсвэл бэхэлсэн палитр цэнхэрт юу зурна, тэр л байна. `ColorDisplay`
гарыг хэзээ ч авдаггүй.

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| Left, Right | Өмнөх эсвэл дараагийн өнгө, төгсгөлөөс эхэнд эргэж |
| Up, Down | Нэг мөр дээш эсвэл доош; захаас гарвал дараагийн баганад шилжих тул товчийг дарсаар байвал бүх өнгөөр явна |

Хулганаар дарвал хулганы заагчийн доорх нүдийг сонгоно; нэг нүдэн дээр очиход өнгөний нэр харагдана.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `ColorSelector`](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Загварын хүснэгт](../06-stylesheets.md)
