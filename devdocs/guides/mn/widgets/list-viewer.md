<!-- source: 5b7e60cc24ee -->
# ListViewer

Өөрийн хүрээ доторх, заагчтай гүйлгэдэг жагсаалт: Turbo Vision-ийн `TListViewer`. Мөрүүдээ өөрөө зурдаг тул мөр нь
ямар ч утга байж болох бөгөөд хэзээ ч виджет биш; жагсаалт мөрүүдээсээ урт болмогц баруун хүрээн дээр гүйлгэх мөр
гарч ирнэ. [TreeView](tree-view.md), [FileList](file-list.md) ба [HistoryList](history-list.md) нь ийм төрлийн
жагсаалтууд.

![Харилцах цонхон дахь өнгөний схемийн жагсаалт, заагч "nord" дээр](../../en/widgets/shots/list-viewer.svg)

## Тэмдэглэгээнд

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

Харилцах цонхонд жагсаалт DOS Navigator-ийнх шиг өөрийн хүрээгүй байна (`framed: False`): харилцах цонхны хүрээ
хангалттай бөгөөд гүйлгэх мөр сүүлийн баганыг эзэлнэ. `items` ба `cursor`-т эхний утгыг өгдөг, хэзээ ч холбодоггүй:
жагсаалт заагчаа өөрөө хөдөлгөдөг, мөн жагсаалт өөрчлөгдсөнд тооцогдохын тулд түүнийг байранд нь өөрчлөхгүй, солих
хэрэгтэй (`schemes.items = [*schemes.items, "ember"]`).

## Python-д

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

`selected` нь заагчийн доорх зүйл (`schemes.selected == "nord"`), хоосон жагсаалтад `None`.

Мөр юу харуулах, хүрээний бичвэрүүд ба Enter юу гэсэн үг болохыг дахин тодорхойлох методуудаар заана:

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

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `items` | `[]` | Жагсаах зүйлс. Эхний утгыг өгдөг, хэзээ ч холбодоггүй; өөрчлөхийн тулд солино уу. |
| `cursor` | `0` | Заагчийн байгаа мөр. Эхний утгыг өгдөг, хэзээ ч холбодоггүй. |
| `scroll` | `0` | Харагдах эхний мөр; заагчийг өөрөө дагана. |
| `header` | `0` | Баганын гарчигт зориулж дээд хүрээний доор үлдээх мөрүүд. |
| `framed` | `True` | Жагсаалт өөрийн хүрээг зурах эсэх; унтраавал гүйлгэх мөр сүүлийн баганыг эзэлнэ. |
| `tooltips` | `[]` | Зүйл бүрийн зөвлөмж, зүйлсийн дарааллаар. |
| `page_keys` | `True` | PgUp ба PgDn жагсаалтыг хуудсаар гүйлгэх эсэх; унтраавал гадагш (табын харагдац руу) дамжина. |
| `error` | `None` | Мөрүүдийн оронд харуулах мессеж. |

Заагчийн мөр зөвхөн жагсаалт гарыг барьж буй үед харагдана.

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| Up, Down | Өмнөх эсвэл дараагийн мөр |
| PgUp, PgDn | Нэг хуудас дээш эсвэл доош |
| Home, End | Эхний эсвэл сүүлийн мөр |
| Enter | `choose()`: дэд класс заах хүртэл юу ч хийхгүй |

Дарах нь заагчийг шилжүүлж, товчийг дарсаар байхад түүнийг чирж, ирмэгээс цааш гүйлгэнэ; давхар дарах нь
`choose()`; хулганы дугуй гурван мөр гүйлгэнэ.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `ListViewer`](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
