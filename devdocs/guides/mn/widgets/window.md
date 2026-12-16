<!-- source: 7ab097e11283 -->
# Window

[Desktop](desktop.md) дээрх, хэрэглэгч чирч, хэмжээг нь өөрчилж, томруулж, хааж болох хүрээтэй цонх: Turbo Vision-ий
`TWindow`. Цонхнууд давхцана; хамгийн дээрх нь идэвхтэй бөгөөд гарыг барина.

![Жагсаалт агуулсан "Bookmarks" гарчигтай цонх](../../en/widgets/shots/window.svg)

## Тэмдэглэгээнд

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

Тэгш өнцөгт бол төлөв: чирэх, хэмжээ өөрчлөх, томруулах нь `x`, `y`, `width`, `height`-ийг онооно, тиймээс
тэдгээрт эхний утгыг холболтоор биш, `=`-ээр өг.

## Python-д

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

Цонхыг ажлын талбар дээр нээж харуулна; ажлын талбар түүнийг дугаарлаж, хамгийн дээр гаргаж, гарыг өгнө:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `title` | `""` | Дээд захын төвд харагдана. |
| `number` | `0` | Win+1 .. Win+9 ба цонхны зурвас дахь байр; ажлын талбар өгнө. |
| `closable` | `True` | `[■]` тэмдэг зурагдаж, цонхыг хаах эсэх. |
| `zoomable` | `True` | `[↑]` тэмдэг зурагдаж, гарчиг дээр давхар дарахад томруулах эсэх. |
| `resizable` | `True` | Баруун доод булан нь бариул эсэх. |
| `tileable` | `True` | *Цонх > Дэргэдэх* ба *Шаталсан* түүнийг байрлуулах эсэх. |
| `min_width`, `min_height` | `16`, `6` | Хэмжээ өөрчлөхөд хүрч болох хамгийн бага хэмжээ. |
| `zoomed` | `False` | Ажлын талбарыг бүхэлд нь дүүргэж байгаа эсэх; `toggle_zoom()`-оор сэлгэнэ, хэзээ ч холбогддоггүй. |
| `first_focus` | `None` | Цонх идэвхжих бүрт гар очих удирдлагын элемент. |
| `local_menu` | `None` | Түүн дээр баруун товчоор дарах эсвэл Shift+F10-аар нээгдэх цэс; [ContextMenu](context-menu.md)-г үзнэ үү. |
| `help_topic` | `""` | Идэвхтэй байх үед F1-ийн харуулах зүйл. |

Алдах зүйлтэй цонх `must_ask()`-аас `True` буцааж, `ask_to_close()` дотор асууна; хаах тэмдэг, Ctrl+F4,
*Бүгдийг хаах* ба програмаас гарах нь тэдгээрээр дамжина.

## Товчнууд

Ажлын талбарын товчнууд идэвхтэй цонхонд үйлчилнэ:

| Товч | Юу хийдэг |
|---|---|
| Ctrl+F5 | Хэмжээ ба байрлал: сумнууд зөөнө, Shift+сумнууд хэмжээг өөрчилнө, Enter хадгална, Esc буцаана |
| Alt+Z | Томруулна, эсвэл буцаана |
| F9, Shift+F9 | Дараагийн эсвэл өмнөх цонх |
| Ctrl+F4 | Хаана |
| Alt+0 | Цонхны жагсаалт ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Тэр дугаартай цонх |

Гарчгаас чирвэл зөөнө, бариулаас чирвэл хэмжээг өөрчилнө, `[■]` дээр дарвал хаана.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `Window`](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Цонх ба цэс](../10-windows-and-menus.md)
