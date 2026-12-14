<!-- source: 52603f794f43 -->
# WindowManagerDialog

*نافذة > قائمة* (Alt+0): *مدير النوافذ* في DOS Navigator. يسرد نوافذ [Desktop](desktop.md)، والتي في الأعلى أولا، في [WindowList](window-list.md)؛ يُجيب زر موافق بالنافذة التي تحت المؤشر، ويغلق زر إغلاق تلك النافذة ويبقى مفتوحا ما دامت هناك نوافذ باقية.

![مدير النوافذ يسرد ثلاث نوافذ](../../en/widgets/shots/window-manager-dialog.svg)

يفتحه سطح المكتب بنفسه للأمر `WindowManager` (Alt+0، Win+0) ويقدّم النافذة المختارة إلى الأمام، فلا يحتاج التطبيق عادة إلى أكثر من المفتاح.

## في الترميز

يشتق منه مستند ليغيّر ما يقوله أو صفحة المساعدة التي يطلبها زر المساعدة فيه؛ في النصف المكتوب يدويا القائمة هي `windows` والأزرار `pick` و`shut` و`abandon` و`helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## في Python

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

شغّله كأي مربع حوار، من مهمة يبدؤها المعالج، ولا تنتظره أبدا داخل المعالج:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## الخصائص

| الاسم | ما هو |
|---|---|
| `desktop` | سطح المكتب الذي تُسرد نوافذه؛ وسيط المُنشئ. |
| `windows` | الـ [WindowList](window-list.md). |
| `refresh()` | يسرد النوافذ المرئية في سطح المكتب من جديد، والتي في الأعلى أولا. |
| `accept()` | النافذة التي تحت المؤشر: إجابة مربع الحوار. |
| `close_selected()` | يغلق النافذة التي تحت المؤشر، سائلا أولا إن وجب ذلك. |

هو [Dialog](dialog.md) بحجم 70 في 14، وكل مستطيل فيه هو مستطيل الأصل. يكون زر إغلاق رماديا ما دامت النافذة التي تحت المؤشر ليست `closable`، ويُغلق مربع الحوار حين تُغلق آخر نافذة.

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| Enter، Alt+K | الإجابة بالنافذة التي تحت المؤشر |
| Alt+L | إغلاق تلك النافذة |
| 1 .. 9 | الإجابة بالنافذة ذات ذلك الرقم |
| Esc | إلغاء |
| Alt+H | المساعدة: الأمر `Help` في التطبيق |

## انظر أيضا

- [`WindowManagerDialog` في مرجع المكتبة](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md)، [Window](window.md)، [Desktop](desktop.md)، [Dialog](dialog.md)
- [النوافذ والقوائم](../10-windows-and-menus.md)
