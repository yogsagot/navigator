<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Цонх > Жагсаалт* (Alt+0): DOS Navigator-ийн *Цонхны менежер*. Энэ нь [Desktop](desktop.md)-ийн цонхнуудыг дээд
талынхаас нь эхлэн [WindowList](window-list.md)-д жагсаана; OK нь заагчийн доорх цонхоор хариулж, *Хаах* нь тэр
цонхыг хаах бөгөөд цонх үлдсэн л бол харилцах цонх нээлттэй үлдэнэ.

![Гурван цонхыг жагсаасан Цонхны менежер](../../en/widgets/shots/window-manager-dialog.svg)

Ажлын талбар үүнийг `WindowManager` тушаалд (Alt+0, Win+0) өөрөө нээж, сонгосон цонхыг урд нь гаргадаг тул
програмд ихэвчлэн товчноос өөр юу ч хэрэггүй.

## Тэмдэглэгээнд

Баримт бичиг юу хэлэх, эсвэл *Тусламж* товч нь аль тусламжийн хуудсыг хүсэхийг өөрчлөхийн тулд түүнээс удамшина;
гараар бичсэн хагаст жагсаалт нь `windows`, товчнууд нь `pick`, `shut`, `abandon` ба `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Python-д

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

Бусад харилцах цонхтой адил, боловсруулагчийн эхлүүлсэн даалгавраас ажиллуулна, хэзээ ч боловсруулагч дотор хүлээхгүй
(await):

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Шинж чанарууд

| Нэр | Юу вэ |
|---|---|
| `desktop` | Цонхнууд нь жагсаагдах ажлын талбар; байгуулагчийн аргумент. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Ажлын талбарын харагдах цонхнуудыг дээд талынхаас нь эхлэн дахин жагсаах. |
| `accept()` | Заагчийн доорх цонх: харилцах цонхны хариу. |
| `close_selected()` | Заагчийн доорх цонхыг хаах, шаардлагатай бол эхлээд асууна. |

Энэ нь 70-аас 14 хэмжээтэй [Dialog](dialog.md) бөгөөд тэгш өнцөгт бүр нь эх хувилбарынх. Заагчийн доорх цонх
`closable` биш байх үед *Хаах* саарал байх ба сүүлийн цонх хаагдахад харилцах цонх хаагдана.

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| Enter, Alt+K | Заагчийн доорх цонхоор хариулах |
| Alt+L | Тэр цонхыг хаах |
| 1 .. 9 | Тэр дугаартай цонхоор хариулах |
| Esc | Болих |
| Alt+H | Тусламж: програмын `Help` тушаал |

## Мөн үзнэ үү

- [Сангийн лавлах дахь `WindowManagerDialog`](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Цонх ба цэс](../10-windows-and-menus.md)
