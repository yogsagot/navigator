<!-- source: 7ab097e11283 -->
# Window

نافذة مؤطَّرة على [Desktop](desktop.md) يستطيع المستخدم سحبها وتغيير حجمها وتكبيرها وإغلاقها: `TWindow` من Turbo Vision. النوافذ تتراكب؛ والعليا هي النشطة ولها لوحة المفاتيح.

![نافذة عنوانها "Bookmarks" فيها قائمة](../../en/widgets/shots/window.svg)

## في الترميز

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

المستطيل حالة: السحب وتغيير الحجم والتكبير تُسند `x` و`y` و`width` و`height`، فأعطها قيما ابتدائية بـ `=`، لا بربط أبدا.

## في Python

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

تُعرض النافذة بفتحها على سطح مكتب، فيرقّمها ويضعها في الأعلى ويعطيها لوحة المفاتيح:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `title` | `""` | يُعرض في وسط الحافة العلوية. |
| `number` | `0` | مكانها في Win+1 .. Win+9 وفي شريط النوافذ؛ يعطيها إياه سطح المكتب. |
| `closable` | `True` | هل تُرسم الأيقونة `[■]` وهل تُغلقها. |
| `zoomable` | `True` | هل تُرسم الأيقونة `[↑]` وهل يكبّرها النقر المزدوج على العنوان. |
| `resizable` | `True` | هل الزاوية السفلى اليمنى مقبض لتغيير الحجم. |
| `tileable` | `True` | هل يرتّبها *نافذة > رصف* و*متتالية*. |
| `min_width`, `min_height` | `16`, `6` | أصغر ما يمكن أن يجعلها تغيير الحجم. |
| `zoomed` | `False` | تملأ سطح المكتب كله؛ يبدّلها `toggle_zoom()`، ولا تُربط أبدا. |
| `first_focus` | `None` | عنصر التحكم الذي تذهب إليه لوحة المفاتيح كلما صارت نشطة. |
| `local_menu` | `None` | القائمة التي تفتحها النقرة اليمنى أو Shift+F10 فوقها؛ انظر [ContextMenu](context-menu.md). |
| `help_topic` | `""` | ما يعرضه F1 ما دامت نشطة. |

النافذة التي لديها ما تخسره تعيد `True` من `must_ask()` وتسأل في `ask_to_close()`؛ وأيقونة الإغلاق وCtrl+F4 و*إغلاق الكل* والخروج كلها تمر عبرهما.

## المفاتيح

مفاتيح سطح المكتب تعمل على النافذة النشطة:

| المفتاح | ما يفعله |
|---|---|
| Ctrl+F5 | الحجم والنقل: الأسهم تنقل، وShift+الأسهم تغيّر الحجم، وEnter يُبقي، وEsc يتراجع |
| Alt+Z | تكبير، أو العودة |
| F9، Shift+F9 | النافذة التالية أو السابقة |
| Ctrl+F4 | إغلاق |
| Alt+0 | قائمة النوافذ ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | النافذة التي تحمل ذلك الرقم |

السحب على العنوان ينقلها، والسحب على المقبض يغيّر حجمها، والنقر على `[■]` يُغلقها.

## انظر أيضا

- [`Window` في مرجع المكتبة](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md)، [WindowStrip](window-strip.md)، [WindowManagerDialog](window-manager-dialog.md)
- [النوافذ والقوائم](../10-windows-and-menus.md)
