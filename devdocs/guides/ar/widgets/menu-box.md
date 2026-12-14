<!-- source: ca7062c22550 -->
# MenuBox

قائمة واحدة مفتوحة: عمود مؤطَّر من المداخل أحدها محدَّد، يُرسم كما يرسمه `TMenuBox.Draw` في Turbo Vision. يُسقط [MenuBar](menu-bar.md) واحدا تحت تسميته، وتفتح [PopupMenu](popup-menu.md) واحدا في أي مكان؛ و`MenuBox` هو ما يرسمانه، ولا يأخذ مفاتيح خاصة به.

![مربع قائمة عنوانه "Edit"، المدخل الثاني محدَّد وآخر رمادي](../../en/widgets/shots/menu-box.svg)

نادرا ما ينشئ التطبيق مربعا بنفسه: يكتب [SubMenu](menu-bar.md#submenu-وmenuitem-وmenuline) ويدع شريطا أو قائمة منبثقة تفتحه. أنشئ واحدا مباشرة لترسم قائمة لا تأخذ لوحة المفاتيح، كمعاينة مثلا.

## في الترميز

ما يعرضه المربع هو مداخل `SubMenu`؛ أما المربع نفسه فيُنشئه من يفتحه:

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## في Python

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` هو `(width, height)` الذي يأخذه مربع للقائمة *menu*: أعرض مدخل زائد ستة، ومفتاحه ومسافتان، ولا يقل عن عشرة أبدا؛ وصف لكل مدخل واثنان للإطار. والمربع المفتوح بأقصر من ذلك يُمرَّر، مع `▲` و`▼` على إطاره حيث تختفي مداخل.

## الخصائص

| الاسم | القيمة الافتراضية | ما هي |
|---|---|---|
| `menu` | `None` | الـ `SubMenu` المعروضة؛ الوسيط الأول للمُنشئ. |
| `current` | `-1` | المدخل المحدَّد، فهرس في `entries()`؛ و-1 لعدم تحديد شيء. |
| `title` | `""` | تسمية في وسط الإطار العلوي؛ يتّسع المربع ليحملها. |
| `footer` | `""` | تسمية في وسط الإطار السفلي. |
| `behind` | `None` | الويدجت الذي تقرّر وجهة نظره أي المداخل مفعَّلة. |
| `shadow` | `True` | يلقي ظل Turbo Vision. |

يكون المدخل رماديا حين يكون `disabled` أو حين لا يستطيع شيء تشغيل أمره من `behind`؛ والمفتاح الثنائي الحالة المشغَّل تُوضع بجانبه العلامة `√`. أجزاؤه لورقة الأنماط: `MenuBox::item` و`MenuBox::hotkey`، ولكل منهما `:selected` و`:disabled`.

## المفاتيح

لا شيء: الشريط أو القائمة المنبثقة التي فتحته هي التي تحرّك `current` وتختار. `step(delta)` و`move(delta)` و`page(delta)` هي ما تحرّكه به، متخطّية الفواصل.

## انظر أيضا

- [`MenuBox` في مرجع المكتبة](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md)، [PopupMenu](popup-menu.md)، [ContextMenu](context-menu.md)
- [النوافذ والقوائم](../10-windows-and-menus.md)
