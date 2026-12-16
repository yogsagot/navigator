<!-- source: 4d80a046ef86 -->
# WindowList

Мөрүүд нь цонхнууд байдаг жагсаалт: DOS Navigator-ийн `TWindowList`, [Цонхны менежер](window-manager-dialog.md)
доторх жагсаалт. Мөр бүр нь цонхны дугаар ба түүний `list_name()`; заагч үйлдэл хийх цонхон дээр байдаг тул
зэрэгцээ жагсаалтыг тааруулж хадгалах шаардлагагүй.

![Харилцах цонх дахь гурван цонхны жагсаалт, тус бүр дугаартай](../../en/widgets/shots/window-list.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList

#: Pick one of the open windows.
PickWindowDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Go to window"

    WindowList:
        id: windows
        x: 2
        y: 2
        height: 5
        anchors:
            right: 2
        on_chosen: root.close(event.node)
```

Жагсаалтыг Python-оос дүүргэнэ: `dialog.windows.show(desktop.windows())`.

## Python-д

<!-- shot: 46x14 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList


def example() -> Dialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    dialog = Dialog(title="Go to window", modal_width=40, modal_height=12)
    windows = WindowList(parent=dialog, x=2, y=2, width=36, height=5)
    windows.show(list(reversed(desktop.windows())))   # top first
    return dialog
```

`show(windows)` тэдгээрийг жагсааж, шинэ цонх бүрээс `list_name()`-ийг нь нэг удаа асууна; нэр нь хоосон цонх
жагсаалтад орохгүй. `selected` бол заагчийн доорх цонх.

## Шинж чанарууд

`WindowList` бол [ListViewer](list-viewer.md); түүний `items` нь цонхнууд.

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `items` | `[]` | Жагсаасан цонхнууд; `show()`-оор онооно. |
| `cursor` | `0` | Заагч байгаа мөр. |
| `selected` | | Заагчийн доорх цонх, эсвэл None. |

## Үйл явдал ба товчнууд

| Товч | Юу хийдэг |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Заагчийг шилжүүлнэ |
| Enter, давхар дарах | `ChosenEvent` илгээнэ, түүний `node` нь цонх |
| 1 .. 9 | Тэр дугаартай цонхыг шууд сонгоно |

## Мөн үзнэ үү

- [Сангийн лавлах дахь `WindowList`](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Цонх ба цэс](../10-windows-and-menus.md)
