<!-- source: ca7062c22550 -->
# MenuBox

ایک کھلا مینو: آئٹمز کا ایک فریم والا کالم جس میں ایک آئٹم منتخب ہوتا ہے، اسی طرح ڈرا کیا گیا جیسے Turbo Vision کا `TMenuBox.Draw` ڈرا کرتا ہے۔ [MenuBar](menu-bar.md) اپنے کیپشن کے نیچے ایک کھولتا ہے اور [PopupMenu](popup-menu.md) کہیں بھی ایک کھولتا ہے؛ `MenuBox` وہ ہے جو وہ ڈرا کرتے ہیں، اور اپنی کوئی کلید نہیں لیتا۔

![ایک مینو باکس جس کا عنوان "Edit" ہے، دوسرا آئٹم منتخب اور ایک مدھم](../../en/widgets/shots/menu-box.svg)

ایپلیکیشن شاذ ہی خود باکس بناتی ہے: وہ [SubMenu](menu-bar.md#submenu-menuitem-اور-menuline) لکھتی ہے اور کسی بار یا پاپ اپ کو اسے کھولنے دیتی ہے۔ ایسا مینو ڈرا کرنے کے لیے جو کی بورڈ نہیں لیتا، جیسے پیش منظر (preview)، اسے براہ راست بنائیں۔

## مارک اپ میں

باکس جو دکھاتا ہے وہ ایک `SubMenu` کے آئٹمز ہیں؛ باکس خود وہ بناتا ہے جو اسے کھولتا ہے:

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

## Python میں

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

`MenuBox.measure(menu)` وہ `(width, height)` ہے جو *menu* کا باکس لیتا ہے: سب سے چوڑا آئٹم جمع چھ، اس کی کلید اور دو خالی جگہیں، کبھی دس سے کم نہیں؛ ہر آئٹم کی ایک قطار اور فریم کے لیے دو۔ اس سے چھوٹا کھولا گیا باکس اسکرول ہوتا ہے، اور جہاں آئٹمز چھپے ہوں وہاں اس کے فریم پر `▲` اور `▼` ہوتے ہیں۔

## پراپرٹیز

| نام | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `menu` | `None` | دکھایا جانے والا `SubMenu`؛ کنسٹرکٹر کا پہلا آرگیومنٹ۔ |
| `current` | `-1` | منتخب آئٹم، `entries()` میں ایک انڈیکس؛ کوئی نہ ہو تو -1۔ |
| `title` | `""` | اوپری فریم کے درمیان ایک کیپشن؛ باکس اسے سمونے کے لیے چوڑا ہو جاتا ہے۔ |
| `footer` | `""` | نچلے فریم کے درمیان ایک کیپشن۔ |
| `behind` | `None` | وہ ویجٹ جس کے نقطۂ نظر سے طے ہوتا ہے کہ کون سے آئٹمز فعال ہیں۔ |
| `shadow` | `True` | یہ Turbo Vision کا سایہ ڈالتا ہے۔ |

آئٹم تب مدھم ہوتا ہے جب وہ `disabled` ہو یا `behind` سے کوئی اس کی کمانڈ نہ چلا سکے؛ جو ٹوگل آن ہو اس پر `√` کا نشان لگتا ہے۔ اسٹائل شیٹ کے لیے اس کے حصے: `MenuBox::item` اور `MenuBox::hotkey`، ہر ایک `:selected` اور `:disabled` کے ساتھ۔

## کلیدیں

کوئی نہیں: جس بار یا پاپ اپ نے اسے کھولا وہی `current` کو حرکت دیتا اور چنتا ہے۔ `step(delta)`، `move(delta)` اور `page(delta)` سے وہ اسے حرکت دیتے ہیں، الگ کرنے والی لائنیں چھوڑتے ہوئے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `MenuBox`](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md)، [PopupMenu](popup-menu.md)، [ContextMenu](context-menu.md)
- [ونڈوز اور مینو](../10-windows-and-menus.md)
