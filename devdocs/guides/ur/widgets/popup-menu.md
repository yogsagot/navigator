<!-- source: 2dc25dfcc489 -->
# PopupMenu

اکیلا، کہیں بھی کھولا گیا مینو باکس، جو چنے گئے آئٹم کے ساتھ جواب دیتا ہے: Turbo Vision کا `TMenuPopup`، جسے DOS Navigator پینل کے اوپر ڈرائیو کے حروف پیش کرنے کے لیے چلاتا تھا۔ یہ ڈائیلاگ باکس کی طرح چلتا ہے: `execute()` چنا گیا `MenuItem` لوٹاتا ہے، یا Esc پر None۔

![ایک پاپ اپ جس کا عنوان "Go to" ہے، اس کا Recent ذیلی مینو ساتھ کھلا ہے](../../en/widgets/shots/popup-menu.svg)

اس کے آئٹمز کو کسی کمانڈ کی ضرورت نہیں: پاپ اپ آئٹم کے ساتھ جواب دیتا ہے، اور کال کرنے والا اس پر عمل کرتا ہے۔ جو آئٹم کسی کمانڈ کا نام لیتا ہے وہ تب تک مدھم رہتا ہے جب تک کوئی اسے نہ چلا سکے۔

## مارک اپ میں

آئٹمز ایک `SubMenu` ہیں، جو کسی بھی مینو کی طرح اعلان کیا جاتا ہے؛ پاپ اپ Python سے بنایا اور چلایا جاتا ہے:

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

## Python میں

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

اسے اس ٹاسک سے چلائیں جو ہینڈلر شروع کرتا ہے، ہینڈلر کے اندر کبھی await نہ کریں، اور جواب پڑھیں:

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

## پراپرٹیز

سب کنسٹرکٹر کی ہیں: `PopupMenu(menu, x, y, *, ...)`۔

| آرگیومنٹ | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `menu` | ایک خالی `SubMenu` | آئٹمز۔ |
| `x`, `y` | `0`, `0` | اسکرین پر باکس کا اوپری بایاں کونا؛ اگر باکس نہ سمائے تو اسے واپس اسکرین پر لایا جاتا ہے۔ |
| `current` | `-1` | کھلتے وقت منتخب آئٹم؛ -1 ہو تو پہلا جو منتخب ہو سکے۔ |
| `title`, `footer` | `""` | باکس کے اوپری اور نچلے فریم میں کیپشن۔ |
| `behind` | `None` | وہ ویجٹ جس کے نقطۂ نظر سے طے ہوتا ہے کہ آئٹم کی کمانڈ فعال ہے یا نہیں۔ |
| `keys` | `()` | وہ کلیدیں جو باکس کو منتخب آئٹم پر بند کرتی ہیں؛ `pressed` بتاتا ہے کون سی، `selected` کہاں۔ |
| `buttons` | `("left",)` | ماؤس کے وہ بٹن جو چنتے ہیں؛ سیاقی مینو (context menu) `"right"` شامل کرتا ہے۔ |
| `submenu` | `None` | `(index, current)`: پہلے باکس کا ایک ذیلی مینو جو فوراً کھلے، اور اس کا منتخب کیا جانے والا آئٹم۔ |
| `hints` | `()` | اس کے کھلے رہنے تک کلیدی پٹی کیا کہتی ہے، `(label, caption)` جوڑوں کی صورت۔ |
| `help_topic` | `""` | جب منتخب آئٹم کسی موضوع کا نام نہ لے تو F1 کیا دکھاتا ہے۔ |

بند ہونے کے بعد، `selected` اس آئٹم کا انڈیکس ہے جو منتخب تھا اور `pressed` وہ `keys` کی کلید جس نے اسے بند کیا، یا None۔ اسکرین سے اونچا باکس اسکرین تک کاٹ دیا جاتا ہے اور اسکرول ہوتا ہے۔

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| Up، Down، Home، End | حرکت، الگ کرنے والی لائنیں چھوڑتے ہوئے اور سرے سے گھوم کر |
| PgUp، PgDn | باکس کی اونچائی جتنی، جب وہ اسکرول ہوتا ہو |
| Enter، نشان زد حرف | چننا؛ ذیلی مینو اپنے آئٹم کے ساتھ کھلتا ہے |
| Right، Left | منتخب ذیلی مینو کھولنا؛ سب سے اوپر والا باکس بند کرنا |
| Esc | سب سے اوپر والا باکس بند کرنا؛ آخری None جواب دیتا ہے |
| F1 | مدد: منتخب آئٹم کا `help_topic` |

کلک اس چیز کو چنتا ہے جس پر بٹن چھوڑا جائے؛ ہر باکس سے باہر دبانا پاپ اپ بند کر دیتا ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `PopupMenu`](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md)، [ContextMenu](context-menu.md)، [MenuBar](menu-bar.md)
- [ونڈوز اور مینو](../10-windows-and-menus.md)
