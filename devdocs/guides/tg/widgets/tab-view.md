<!-- source: 3fe14bd186e9 -->
# TabView

Саҳифаҳо дар пушти қатори варақаҳо, ҳар бор як саҳифа нишон дода мешавад: равзанаи гуфтугӯе, ки якчанд гурӯҳи танзимотро дар бар мегирад. Ҳар фарзанд саҳифа аст ва навиштаҷоти варақаи он `title`-и саҳифа аст. `TabPage` саҳифаест, ки бештар аз ин нест: контейнери унвондор, ки унсурҳои идоракунии он id-ҳои равзанаи гуфтугӯро нигоҳ медоранд.

![Равзанаи гуфтугӯ бо се варақа, саҳифаи General-и он нишон дода шудааст](../../en/widgets/shots/tab-view.svg)

## Дар нишонагузорӣ

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

Сатри якуми саҳифа хати асосии варақаҳо аст: унсурҳои идоракунии онро аз `y: 1` ё поёнтар ҷойгир кунед, мисли равзанаи гуфтугӯе, ки сатри якумаш чаҳорчӯбаи он аст. Ҳар id аз они равзанаи гуфтугӯ аст, новобаста аз он ки дар кадом саҳифа аст (`dialog.temp.value`).

## Дар Python

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

Ҳар виҷет метавонад саҳифа бошад: компоненти худ бо хосияти `title` ҳамон қадар хуб кор мекунад, ки `TabPage`. Саҳифаҳоро бо `tabs.select(index)` иваз кунед, ҳеҷ гоҳ бо таъин кардани `current`: `select` инчунин дигаронро пинҳон мекунад ва клавиатураро мегузаронад.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `current` | `0` | Индекси саҳифаи нишондодашуда. Онро бо `select()` иваз кунед. |
| `side` | `"top"` | `top`: варақаҳои қуттидор бар болои саҳифа; `left`: сутуни варақаҳо дар паҳлӯи он; `simple`: навиштаҷоти содда бар болои хат. |
| `tooltips` | `[]` | Маслиҳати ҳар варақа, мувофиқи саҳифаҳо. |
| `joins_frame` | `False` | Оё нӯгҳои навор бар чаҳорчӯбаи волид меафтанд ва бо он дар шакли Т пайваст мешаванд. |
| `TabPage.title` | `""` | Навиштаҷот дар варақаи саҳифа. |

Хосиятҳои услуб: `border` (`single`) барои варақаҳо ва хати асосӣ; қисмҳо `::tab`, `::selected`, `::arrow` ва `::current`.

| Метод | Чӣ мекунад |
|---|---|
| `select(index)` | Танҳо саҳифаи *index*-ро нишон медиҳад ва клавиатураро ба он медиҳад |
| `pages` | Саҳифаҳо, бо тартиби варақаҳо |
| `page_of(widget)` | Саҳифае, ки виҷет дар он аст |

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Саҳифаи навбатӣ ё қаблӣ, аз ҳар ҷои саҳифа (инчунин Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Ҳамин, магар унсури идоракунии клавиатурадор онҳоро гирад |
| Left, Right, Home, End | Вақте ки клавиатура дар навор аст: варақаи дигар |
| Tab | Аз навор ба саҳифа, ба ҷое ки клавиатура охирин бор дар он буд |

Навор дар тартиби Tab-и равзанаи гуфтугӯ охирин меояд, пас аз тугмаҳои он. Зер кардан дар варақа онро интихоб мекунад; варақаҳое, ки ҷой намегиранд, байни `←` ва `→` варақ мезананд.

## Инчунин нигаред

- [`TabView` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
