<!-- source: 2dc25dfcc489 -->
# PopupMenu

مربع قائمة يُفتح وحده، في أي مكان، ويُجيب بالمدخل المختار: `TMenuPopup` في Turbo Vision، وهو ما كان DOS Navigator يشغّله ليعرض أحرف الأقراص فوق لوحة. يعمل كما يعمل مربع الحوار: يعيد `execute()` الـ `MenuItem` المختار، أو None عند Esc.

![قائمة منبثقة عنوانها "Go to" وقائمتها الفرعية Recent مفتوحة بجانبها](../../en/widgets/shots/popup-menu.svg)

لا تحتاج مداخلها إلى أمر: القائمة المنبثقة تُجيب بالعنصر، والمستدعي يتصرف بناء عليه. أما العنصر الذي يسمّي أمرا فيكون رماديا ما دام لا يوجد شيء يستطيع تشغيله.

## في الترميز

المداخل `SubMenu`، تُعلَن كأي قائمة؛ أما القائمة المنبثقة فتُنشأ وتُشغَّل من Python:

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## في Python

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

شغّلها من مهمة يبدؤها المعالج، ولا تنتظرها أبدا داخل المعالج، واقرأ الإجابة:

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## الخصائص

كلها وسائط المُنشئ: `PopupMenu(menu, x, y, *, ...)`.

| الوسيط | القيمة الافتراضية | ما هو |
|---|---|---|
| `menu` | `SubMenu` فارغة | المداخل. |
| `x`، `y` | `0`، `0` | الركن العلوي الأيسر للمربع على الشاشة؛ يُعاد إليها إن لم يتّسع. |
| `current` | `-1` | المدخل المحدَّد حين تُفتح؛ و-1 لأول مدخل يمكن تحديده. |
| `title`، `footer` | `""` | تسميتان في الإطار العلوي والسفلي للمربع. |
| `behind` | `None` | الويدجت الذي تقرّر وجهة نظره هل أمر المدخل مفعَّل. |
| `keys` | `()` | مفاتيح تغلق المربع على المدخل المحدَّد؛ يقول `pressed` أيها، و`selected` أين. |
| `buttons` | `("left",)` | أزرار الفأرة التي تختار؛ وقائمة السياق تضيف `"right"`. |
| `submenu` | `None` | `(index, current)`: قائمة فرعية من المربع الأول تُفتح فورا، والمدخل الذي يُحدَّد فيها. |
| `hints` | `()` | ما يقوله شريط المفاتيح ما دامت مفتوحة، أزواجا `(label, caption)`. |
| `help_topic` | `""` | ما يعرضه F1 حين لا يسمّي المدخل المحدَّد موضوعا. |

بعد أن تُغلق، `selected` هو فهرس المدخل الذي كان محدَّدا، و`pressed` هو مفتاح `keys` الذي أغلقها، أو None. والمربع الأطول من الشاشة يُقصّ على قدرها ويُمرَّر.

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| Up، Down، Home، End | التحرك، متخطّيا الفواصل ودائرا من الطرف إلى الطرف |
| PgUp، PgDn | ارتفاع المربع، حين يُمرَّر |
| Enter، الحرف البارز | الاختيار؛ وتُفتح القائمة الفرعية بجانب مدخلها |
| Right، Left | فتح القائمة الفرعية المحدَّدة؛ إغلاق المربع العلوي |
| Esc | إغلاق المربع العلوي؛ والأخير يُجيب بـ None |
| F1 | المساعدة: `help_topic` الخاص بالمدخل المحدَّد |

النقرة تختار ما يُفلَت الزر عليه؛ والضغط خارج كل المربعات يغلق القائمة المنبثقة.

## انظر أيضا

- [`PopupMenu` في مرجع المكتبة](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md)، [ContextMenu](context-menu.md)، [MenuBar](menu-bar.md)
- [النوافذ والقوائم](../10-windows-and-menus.md)
