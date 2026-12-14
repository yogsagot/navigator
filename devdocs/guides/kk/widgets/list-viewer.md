<!-- source: 5b7e60cc24ee -->
# ListViewer

Өз жақтауының ішіндегі меңзері бар айналмалы тізім: Turbo Vision-ның `TListViewer`. Ол өз жолдарын өзі сызады,
сондықтан жол -- кез келген мән, ешқашан виджет емес; тізім өз жолдарынан ұзын болған кезде оң жақ жақтауда
айналдыру жолағы пайда болады. [TreeView](tree-view.md), [FileList](file-list.md) және
[HistoryList](history-list.md) -- осындай тізімдер.

![Диалог терезесіндегі түс схемаларының тізімі, меңзер "nord" жолында](../../en/widgets/shots/list-viewer.svg)

## Белгілеуде

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

Диалог терезесінде тізім өз жақтауынсыз болады (`framed: False`), DOS Navigator-дағыдай: диалог терезесінің
жақтауы жеткілікті, ал айналдыру жолағы соңғы бағанды алады. `items` және `cursor` бастапқы мәнмен беріледі,
ешқашан байланбайды: тізім меңзерді өзі жылжытады, ал тізім өзгерген деп саналу үшін ол орнында өзгертілмей,
ауыстырылады (`schemes.items = [*schemes.items, "ember"]`).

## Python-да

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` -- меңзер астындағы элемент (`schemes.selected == "nord"`), ал бос тізімде `None`.

Жолдың не көрсететіні, жақтаудың жазулары және Enter-дің мағынасы -- қайта анықталатын әдістер:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `items` | `[]` | Тізімде көрсетілетіні. Бастапқы мәнмен беріледі, ешқашан байланбайды; өзгерту үшін оны ауыстырыңыз. |
| `cursor` | `0` | Меңзер тұрған жол. Бастапқы мәнмен беріледі, ешқашан байланбайды. |
| `scroll` | `0` | Көрсетілген бірінші жол; ол меңзердің артынан өзі жүреді. |
| `header` | `0` | Баған тақырыптары үшін үстіңгі жақтаудың астында қалдырылатын жолдар. |
| `framed` | `True` | Тізім өз жақтауын сыза ма; өшірулі болса, айналдыру жолағы соңғы бағанды алады. |
| `tooltips` | `[]` | Әр элементке бір қалқымалы кеңес, элементтердің ретімен. |
| `page_keys` | `True` | PgUp және PgDn тізімді бет-бетімен айналдыра ма; өшірулі болса, олар сыртқа (қойындылар көрінісіне) өтеді. |
| `error` | `None` | Жолдардың орнына көрсетілетін хабар. |

Меңзер жолы тек тізімде пернетақта болған кезде көрінеді.

## Пернелер

| Перне | Не істейді |
|---|---|
| Up, Down | Алдыңғы немесе келесі жол |
| PgUp, PgDn | Бір бет жоғары немесе төмен |
| Home, End | Бірінші немесе соңғы жол |
| Enter | `choose()`: ішкі класс бірдеңе айтпайынша, ештеңе |

Шерту меңзерді жылжытады, ал басулы тұрған батырма оны сүйрейді және шеттерден асып айналдырады; қос шерту --
`choose()`; дөңгелек үш жолға айналдырады.

## Сондай-ақ қараңыз

- [`ListViewer` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
