<!-- source: 3fe14bd186e9 -->
# TabView

صفحات خلف صف من الألسنة، تُعرض صفحة واحدة في كل مرة: مربع حوار يحمل عدة مجموعات من الإعدادات. كل ابن صفحة، ولسانه يحمل `title` الصفحة تسميةً. و`TabPage` هي الصفحة التي ليست أكثر من ذلك: حاوية ذات عنوان تحتفظ عناصر التحكم فيها بمعرّفات مربع الحوار.

![مربع حوار بثلاثة ألسنة وصفحة General معروضة](../../en/widgets/shots/tab-view.svg)

## في الترميز

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

الصف الأول في الصفحة هو خط قاعدة الألسنة: رتّب عناصر تحكمها بدءا من `y: 1` أو أدنى، كما في مربع حوار صفّه الأول إطاره. كل معرّف هو معرّف مربع الحوار أيا كانت الصفحة التي هو فيها (`dialog.temp.value`).

## في Python

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

أي ويدجت يمكن أن يكون صفحة: مكوّن خاص به خاصية `title` يعمل كما تعمل `TabPage`. غيّر الصفحات بـ `tabs.select(index)`، ولا تُسند إلى `current` أبدا: `select` يُخفي الصفحات الأخرى أيضا وينقل لوحة المفاتيح.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `current` | `0` | فهرس الصفحة المعروضة. غيّره بـ `select()`. |
| `side` | `"top"` | `top`: ألسنة في مربعات فوق الصفحة؛ `left`: عمود من الألسنة بجانبها؛ `simple`: تسميات مجردة فوق خط. |
| `tooltips` | `[]` | تلميح كل لسان، بترتيب الصفحات. |
| `joins_frame` | `False` | هل يقع طرفا الشريط على إطار الأب، فيلتقيان به في وصلات على شكل T. |
| `TabPage.title` | `""` | التسمية على لسان الصفحة. |

خصائص النمط: `border` (`single`) للألسنة وخط القاعدة؛ والأجزاء `::tab` و`::selected` و`::arrow` و`::current`.

| التابع | ما يفعله |
|---|---|
| `select(index)` | يعرض الصفحة *index* وحدها ويعطيها لوحة المفاتيح |
| `pages` | الصفحات، بترتيب الألسنة |
| `page_of(widget)` | الصفحة التي فيها ويدجت ما |

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| Ctrl+PgDn، Ctrl+PgUp | الصفحة التالية أو السابقة، من أي مكان في الصفحة (وكذلك Ctrl+Tab، Ctrl+Shift+Tab) |
| PgDn، PgUp | الشيء نفسه، ما لم يأخذهما عنصر التحكم الذي فيه لوحة المفاتيح |
| Left، Right، Home، End | ولوحة المفاتيح على الشريط: لسان آخر |
| Tab | من الشريط إلى الصفحة، حيث كانت لوحة المفاتيح فيها آخر مرة |

يأتي الشريط آخرا في ترتيب Tab في مربع الحوار، بعد أزراره. النقر على لسان يحدّده؛ والألسنة التي لا تتّسع تُمرَّر بين `←` و`→`.

## انظر أيضا

- [`TabView` في مرجع المكتبة](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` في مرجع المكتبة](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md)، [Dialog](dialog.md)، [StackLayout](stack-layout.md)
