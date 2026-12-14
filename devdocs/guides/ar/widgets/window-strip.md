<!-- source: f217fd9d443a -->
# WindowStrip

نوافذ [Desktop](desktop.md) على سطر واحد، بالأرقام، والعليا منها معلَّمة؛ والنقر على واحدة يجلبها إلى الأمام، والعجلة تتنقل بينها. يضعه Navigator في الطرف الأيمن من شريط القوائم. ولا يرسم شيئا ما دامت النوافذ أقل من اثنتين، إذ لا تغيب النافذة الواحدة عن النظر أبدا.

![شريط قوائم وشريط النوافذ في طرفه الأيمن، فوق ثلاث نوافذ](../../en/widgets/shots/window-strip.svg)

## في الترميز

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

يأتي الشريط بعد شريط القوائم كي يُرسم فوقه.

## في Python

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `desktop` | `None` | سطح المكتب الذي تُسرد نوافذه. |
| `labels` | `False` | هل تحمل الشريحة `short_name()` الخاص بالنافذة بعد رقمها. |
| `align` | `"left"` | أي طرفي عرضه تلتزم به الشرائح: `"left"` أو `"right"`. |

الأسماء الأطول من العرض تُقص بالتساوي، حتى لا يبقى إلا الأرقام؛ وما لا يتسع بعد ذلك يُعدّ في الآخر بصيغة `+3`. وتلميح الشريحة هو اسم نافذتها كاملا والمفتاح الذي يجلبها إلى الأمام.

أجزاؤه لورقة الأنماط: `WindowStrip::chip` و`WindowStrip::number`، ولكل منهما `:selected` للنافذة العليا.

## الأحداث والمفاتيح

لا يأخذ أي مفتاح. والنقر على شريحة ينشّط تلك النافذة؛ والعجلة فوق الشريط تجلب إلى الأمام الرقم التالي أو السابق، دائرة من الأخير إلى الأول.

## انظر أيضا

- [`WindowStrip` في مرجع المكتبة](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md)، [Window](window.md)، [WindowList](window-list.md)
- [النوافذ والقوائم](../10-windows-and-menus.md)
