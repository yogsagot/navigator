<!-- source: ca7062c22550 -->
# MenuBox

یک منوی باز: ستونی قاب‌دار از مدخل‌ها که یکی از آن‌ها انتخاب شده است، به همان شکلی رسم می‌شود که `TMenuBox.Draw` در Turbo Vision رسم می‌کند. یک [MenuBar](menu-bar.md) آن را زیر عنوانش باز می‌کند و یک [PopupMenu](popup-menu.md) آن را هر جایی باز می‌کند؛ `MenuBox` همان چیزی است که آن‌ها رسم می‌کنند و خودش هیچ کلیدی نمی‌گیرد.

![یک جعبهٔ منو با عنوان «Edit»، مدخل دوم انتخاب‌شده و یکی خاکستری](../../en/widgets/shots/menu-box.svg)

برنامه به‌ندرت خودش جعبه‌ای می‌سازد: [SubMenu](menu-bar.md#submenu-menuitem-و-menuline) را می‌نویسد و می‌گذارد یک نوار یا یک منوی بازشو آن را باز کند. برای رسم منویی که صفحه‌کلید را نمی‌گیرد، مانند یک پیش‌نمایش، یکی را مستقیم بسازید.

## در نشانه‌گذاری

آنچه یک جعبه نشان می‌دهد مدخل‌های یک `SubMenu` است؛ خود جعبه را کسی می‌سازد که آن را باز می‌کند:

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

## در Python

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

`MenuBox.measure(menu)` همان `(width, height)` است که جعبه‌ای برای *menu* می‌گیرد: پهن‌ترین مدخل به‌علاوهٔ شش، کلید آن و دو فاصله، هرگز کمتر از ده؛ برای هر مدخل یک ردیف و دو ردیف برای قاب. جعبه‌ای که کوتاه‌تر از این باز شود پیمایش می‌کند، با `▲` و `▼` روی قابش آن‌جا که مدخل‌هایی پنهان‌اند.

## ویژگی‌ها

| نام | پیش‌فرض | چیست |
|---|---|---|
| `menu` | `None` | `SubMenu` نشان‌داده‌شده؛ نخستین آرگومان سازنده. |
| `current` | `-1` | مدخل انتخاب‌شده، یک اندیس در `entries()`؛ -1 برای هیچ. |
| `title` | `""` | عنوانی در وسط قاب بالایی؛ جعبه برای جا دادن آن پهن‌تر می‌شود. |
| `footer` | `""` | عنوانی در وسط قاب پایینی. |
| `behind` | `None` | ویجتی که از دیدگاه آن تعیین می‌شود کدام مدخل‌ها فعال‌اند. |
| `shadow` | `True` | سایهٔ Turbo Vision را می‌اندازد. |

یک مدخل وقتی خاکستری است که `disabled` باشد یا هیچ چیز نتواند فرمانش را از `behind` اجرا کند؛ کلید دوحالته‌ای که روشن است با `√` تیک می‌خورد. بخش‌های آن برای یک برگهٔ سبک: `MenuBox::item` و `MenuBox::hotkey`، هر کدام با `:selected` و `:disabled`.

## کلیدها

هیچ: نوار یا منوی بازشویی که آن را باز کرده `current` را جابه‌جا می‌کند و انتخاب می‌کند. `step(delta)`، `move(delta)` و `page(delta)` راه‌هایی‌اند که با آن‌ها جابه‌جایش می‌کنند، با گذشتن از جداکننده‌ها.

## همچنین ببینید

- [`MenuBox` در مرجع کتابخانه](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md)، [PopupMenu](popup-menu.md)، [ContextMenu](context-menu.md)
- [پنجره‌ها و منوها](../10-windows-and-menus.md)
