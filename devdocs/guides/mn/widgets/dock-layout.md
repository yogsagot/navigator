<!-- source: c47ab470ac06 -->
# DockLayout

Ирмэгүүдэд наалдсан хүүхдүүд, мөн голд үлдсэн хэсгийг дүүргэсэн нь. Хүүхэд бүр хаана байхаа `dock` загварын заавраар (style hint), хэр зузаан байхаа `basis`-аараа хэлнэ. Өөрөө юу ч зурдаггүй; энд харилцах цонхонд хоёр жагсаалт ба хоёр мөр текстийг агуулж байна.

![Дээд талд нэг мөр, доод талд нэг мөр, зүүн талд жагсаалт, үлдсэнийг дүүргэсэн жагсаалттай харилцах цонх](../../en/widgets/shots/dock-layout.svg)

## Тэмдэглэгээнд

Заавар хүүхдийн `style:` блокод бичигдэнэ. Ирмэгийн хүүхдүүд ирсэн дарааллаараа үлдсэн хэсгээс өөрсдийн зурвасыг хэрчиж авдаг тул эхний `top` хамгийн дээд нь, түүний дараах `left` түүний доороос эхэлнэ.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## Python-д

Ижил зааврыг `merge_style`-аар, mapping эсвэл тодорхойлолтын мөрөөр өгнө:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## Хүүхэд бүрээс уншдаг заавар (hint)

| Заавар (hint) | Анхдагч утга | Юу вэ |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` эсвэл `none`. |
| `basis` | `0` | Хүүхдийн ирмэгийн дагуух зузаан: `top` ба `bottom`-д мөр, `left` ба `right`-д багана. |

- `fill` хүүхэд бүр **ижил** үлдсэн тэгш өнцөгтийг авдаг тул хэд хэдэн нь давхаргууд болж, сүүлийнх нь өмнөхийнхөө дээр зурагдана; тэдгээр нь хүүхдүүдийн дунд хаана ч байсан бүх ирмэгийн дараа байрлана.
- `none` хүүхдийн геометрт хүрэхгүй: бусдын дээгүүр хөвөх зүйлд зориулагдсан.
- Нуугдсан хүүхэд зурвас авахгүй, бусад нь түүний зайг эзэлнэ.

Байрлал өөрийн шинж чанаргүй.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `DockLayout`](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md#байрлал)
