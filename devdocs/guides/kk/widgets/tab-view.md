<!-- source: 3fe14bd186e9 -->
# TabView

Қойындылар қатарының артындағы беттер, бір уақытта бір бет көрсетіледі: бірнеше баптаулар тобын ұстайтын диалог
терезесі. Әрбір еншілес виджет -- бет, ал оның қойындысының жазуы -- беттің `title` мәні. `TabPage` -- бұдан басқа
ештеңесі жоқ бет: басқару элементтері диалог терезесінің id-лерін сақтайтын, тақырыбы бар контейнер.

![Үш қойындысы бар диалог терезесі, оның General беті көрсетілген](../../en/widgets/shots/tab-view.svg)

## Белгілеуде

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

Беттің бірінші жолы -- қойындылардың негізгі сызығы: оның басқару элементтерін `y: 1` жолынан немесе одан төменнен
бастап орналастырыңыз, бірінші жолы жақтауы болып табылатын диалог терезесіндегідей. Әр id қай бетте тұрса да
диалог терезесіне тиесілі (`dialog.temp.value`).

## Python-да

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

Кез келген виджет бет бола алады: `title` қасиеті бар өз компонентіңіз `TabPage` сияқты жақсы жұмыс істейді.
Беттерді `current` мәнін меншіктеу арқылы емес, `tabs.select(index)` арқылы ауыстырыңыз: `select` басқаларын да
жасырады және пернетақтаны жылжытады.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `current` | `0` | Көрсетілген беттің индексі. Оны `select()` арқылы өзгертіңіз. |
| `side` | `"top"` | `top`: беттің үстіндегі қорапты қойындылар; `left`: оның жанындағы қойындылар бағаны; `simple`: сызықтың үстіндегі жалаңаш жазулар. |
| `tooltips` | `[]` | Әр қойындының қалқымалы кеңесі, беттермен бірдей ретпен. |
| `joins_frame` | `False` | Жолақтың ұштары ата-ана виджеттің жақтауында жатып, онымен Т-тәрізді қосылыстармен түйісе ме. |
| `TabPage.title` | `""` | Беттің қойындысындағы жазу. |

Стиль қасиеттері: қойындылар мен негізгі сызық үшін `border` (`single`); бөліктері `::tab`, `::selected`,
`::arrow` және `::current`.

| Әдіс | Не істейді |
|---|---|
| `select(index)` | *index* бетін жалғыз көрсетіп, оған пернетақтаны беру |
| `pages` | Беттер, қойындылар ретімен |
| `page_of(widget)` | Виджет тұрған бет |

## Пернелер

| Перне | Не істейді |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Беттің кез келген жерінен келесі немесе алдыңғы бет (сондай-ақ Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Дәл солай, егер пернетақтасы бар басқару элементі оларды өзі алмаса |
| Left, Right, Home, End | Пернетақта жолақта болғанда: басқа қойынды |
| Tab | Жолақтан бетке, ондағы пернетақта соңғы рет болған жерге |

Жолақ диалог терезесінің Tab ретінде соңғы, оның батырмаларынан кейін тұрады. Қойындыны шерту оны таңдайды;
сыймайтын қойындылар `←` пен `→` арасында айналады.

## Сондай-ақ қараңыз

- [`TabView` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
