<!-- source: 4d80a046ef86 -->
# WindowList

قائمة صفوفها نوافذ: `TWindowList` من DOS Navigator، القائمة التي داخل [مدير النوافذ](window-manager-dialog.md). كل صف هو رقم النافذة و`list_name()` الخاص بها؛ والمؤشر على النافذة التي يُعمل عليها، فلا تُحفظ قائمة موازية متزامنة معها.

![قائمة من ثلاث نوافذ في مربع حوار، لكل منها رقمها](../../en/widgets/shots/window-list.svg)

## في الترميز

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

تُملأ القائمة من Python: `dialog.windows.show(desktop.windows())`.

## في Python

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

`show(windows)` يسردها، ويسأل كل نافذة جديدة عن `list_name()` مرة واحدة؛ والنافذة التي اسمها فارغ تُترك خارجها. و`selected` هي النافذة التي تحت المؤشر.

## الخصائص

`WindowList` هو [ListViewer](list-viewer.md)؛ و`items` الخاصة به هي النوافذ.

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `items` | `[]` | النوافذ المسرودة؛ تُضبط عبر `show()`. |
| `cursor` | `0` | الصف الذي عليه المؤشر. |
| `selected` | | النافذة التي تحت المؤشر، أو None. |

## الأحداث والمفاتيح

| المفتاح | ما يفعله |
|---|---|
| Up، Down، PgUp، PgDn، Home، End | يحرّك المؤشر |
| Enter، نقرة مزدوجة | يُطلق `ChosenEvent`، و`node` فيه هي النافذة |
| 1 .. 9 | يختار النافذة التي تحمل ذلك الرقم مباشرة |

## انظر أيضا

- [`WindowList` في مرجع المكتبة](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md)، [ListViewer](list-viewer.md)، [Window](window.md)
- [النوافذ والقوائم](../10-windows-and-menus.md)
