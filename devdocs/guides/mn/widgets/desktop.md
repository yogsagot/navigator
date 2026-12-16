<!-- source: 1c0cf3dcafd1 -->
# Desktop

Цонхнууд байрладаг давхарга: Turbo Vision-ий `TDeskTop`, дэвсгэргүйгээр. Цонхнуудын дарааллыг хадгалж (хамгийн дээд нь гарыг барина), тэднийг 1-ээс 9 хүртэл дугаарлаж, цонхны тушаалуудыг гүйцэтгэнэ: томруулах, дараагийнх, хаах, дэргэдэх, шаталсан, жагсаалт. Ажлын талбар өөрөө юу ч зурдаггүй тул түүний ард байгаа зүйл цонхнуудын хооронд харагдана; энд энэ нь DOS Navigator-ийн ажлын талбарын хээ юм.

![Ажлын талбар дээрх давхцсан хоёр цонх, хоёр дахь нь дээр нь, идэвхтэй](../../en/widgets/shots/desktop.svg)

## Тэмдэглэгээнд

Ажлын талбарын хүүхэд болгон зарласан цонхнууд эхнээсээ түүн дээр байх бөгөөд дарааллаар нь дугаарлагдана; сүүлийнх нь хамгийн дээр байна. Тэдгээрийн тэгш өнцөгт нь хэрэглэгчийн өөрчилдөг төлөв тул `=`-ээр өгөгдөнө, хэзээ ч холбогдохгүй.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

Ажлын талбарыг цонхнууд байрлаж болох газарт, ихэвчлэн цэсний мөр ба товчны мөрийн хоорондох зурвасыг дүүргэн байрлуулна; түүний хэмжээг байрлуулж буй тал нь холбох бөгөөд ажлын талбар жижгэрэхэд цонх бүрийг түүн дээр буцааж татна.

## Python-д

`open()` цонхыг хамгийн дээр нэмж, дугаарлаж, гарыг түүнд өгнө:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

Дараа нь, програм ажиллаж байх үед:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## Шинж чанар ба методууд

| Нэр | Юу вэ |
|---|---|
| `active_window` | Гарыг барьж буй хамгийн дээд цонх; хоосон ажлын талбар дээр `None`. Реактив. |
| `open_windows` | Цонхнууд нээгдсэн дарааллаараа, нэг нь нээгдэх эсвэл хаагдах бүрт солигддог tuple. Реактив: тэднийг жагсаахын тулд үүнд холбоно. |
| `open(window)` | Цонхыг хамгийн дээр тавьж, дугаарлаж, гарыг түүнд өгнө. |
| `activate(window)` | Цонхыг дээш гаргаж, түүний гарыг хамгийн сүүлд барьсан удирдлагын элементийг буцааж өгнө. |
| `close_window(window)` | Цонхыг авч хаяна; дараагийнх нь идэвхжиж, дугаарууд нягтарна. |
| `windows()` | Цонхнууд, доороос дээш. |
| `window_numbered(n)` | *n* дугаартай цонх, хэрэв байвал. |
| `next_window()`, `previous_window()` | Дараагийн эсвэл өмнөх цонхыг идэвхжүүлнэ. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator-ийн *Цонх > Дэргэдэх*, *Шаталсан* ба *Бүгдийг хаах*. |

## Үйл явдал ба товчнууд

| Үйл явдал | Хэзээ |
|---|---|
| `OpenedEvent` | Програм ажиллаж байх үед цонх нээгдсэн. |
| `EmptiedEvent` | Сүүлийн цонх хаагдсан. |

| Товч | Юу хийдэг |
|---|---|
| Ctrl+F5 | Идэвхтэй цонхны хэмжээг өөрчлөх эсвэл зөөх |
| Alt+Z | Идэвхтэй цонхыг томруулах |
| F9, Shift+F9 | Дараагийн эсвэл өмнөх цонх |
| Ctrl+F4 | Идэвхтэй цонхыг хаах |
| Alt+0, Win+0 | Цонхнуудын жагсаалт |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Тухайн дугаартай цонх |

Товчнууд идэвхтэй цонхны өөрийн хүүхдүүдийн дараа ажлын талбарт хүрдэг тул цонх аль нэгийг нь өөртөө авч болно.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `Desktop`](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Цонх ба цэс](../10-windows-and-menus.md)
