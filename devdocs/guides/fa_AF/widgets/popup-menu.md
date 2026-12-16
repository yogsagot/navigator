<!-- source: 2dc25dfcc489 -->
# PopupMenu

یک جعبهٔ منو که خودبه‌خود، در هر جایی باز می‌شود و با مدخل انتخاب‌شده پاسخ می‌دهد: `TMenuPopup` در Turbo Vision، همان چیزی که DOS Navigator اجرا می‌کرد تا حرف‌های درایو را روی یک پنل پیشنهاد کند. مانند یک کادر گفتگو اجرا می‌شود: `execute()` همان `MenuItem` انتخاب‌شده را برمی‌گرداند، یا برای Esc مقدار None را.

![یک منوی بازشو با عنوان «Go to» که زیرمنوی Recent آن در کنارش باز است](../../en/widgets/shots/popup-menu.svg)

مدخل‌هایش به فرمان نیازی ندارند: منوی بازشو با خود گزینه پاسخ می‌دهد و فراخواننده بر پایهٔ آن عمل می‌کند. گزینه‌ای که فرمانی را نام می‌برد، تا وقتی هیچ چیز نتواند آن فرمان را اجرا کند خاکستری است.

## در نشانه‌گذاری

مدخل‌ها یک `SubMenu` هستند که مانند هر منوی دیگری اعلام می‌شود؛ منوی بازشو از Python ساخته و اجرا می‌شود:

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

## در Python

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

آن را از وظیفه‌ای اجرا کنید که گرداننده آغاز می‌کند، هرگز با await درون خود گرداننده، و پاسخ را بخوانید:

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

## ویژگی‌ها

همه از آنِ سازنده‌اند: `PopupMenu(menu, x, y, *, ...)`.

| آرگومان | پیش‌فرض | چیست |
|---|---|---|
| `menu` | یک `SubMenu` خالی | مدخل‌ها. |
| `x`، `y` | `0`، `0` | گوشهٔ بالا-چپ جعبه روی صفحه؛ اگر جا نشود، به درون صفحه بازگردانده می‌شود. |
| `current` | `-1` | مدخلی که هنگام باز شدن انتخاب شده است؛ -1 برای نخستین مدخلی که می‌تواند باشد. |
| `title`، `footer` | `""` | عنوان‌هایی در قاب بالایی و پایینی جعبه. |
| `behind` | `None` | ویجتی که از دیدگاه آن تعیین می‌شود فرمان یک مدخل فعال است یا نه. |
| `keys` | `()` | کلیدهایی که جعبه را روی مدخل انتخاب‌شده می‌بندند؛ `pressed` می‌گوید کدام، `selected` می‌گوید کجا. |
| `buttons` | `("left",)` | دکمه‌های موس که انتخاب می‌کنند؛ یک منوی زمینه `"right"` را می‌افزاید. |
| `submenu` | `None` | `(index, current)`: زیرمنویی از جعبهٔ نخست که بی‌درنگ باز شود، و مدخلی از آن که انتخاب شود. |
| `hints` | `()` | آنچه نوار کلیدها تا وقتی منو باز است می‌گوید، به‌صورت جفت‌های `(label, caption)`. |
| `help_topic` | `""` | آنچه F1 نشان می‌دهد وقتی مدخل انتخاب‌شده هیچ موضوعی را نام نمی‌برد. |

پس از بسته شدن، `selected` اندیس مدخلی است که انتخاب شده بود و `pressed` کلیدی از `keys` که آن را بست، یا None. جعبه‌ای بلندتر از صفحه به اندازهٔ آن بریده می‌شود و پیمایش می‌کند.

## کلیدها

| کلید | کار آن |
|---|---|
| Up، Down، Home، End | حرکت، با گذشتن از جداکننده‌ها و چرخیدن از آخر به اول |
| PgUp، PgDn | به اندازهٔ بلندی جعبه، وقتی پیمایش می‌کند |
| Enter، حرف برجسته | انتخاب؛ زیرمنو در کنار مدخل خود باز می‌شود |
| Right، Left | باز کردن زیرمنوی انتخاب‌شده؛ بستن جعبهٔ رویی |
| Esc | بستن جعبهٔ رویی؛ آخرین جعبه None پاسخ می‌دهد |
| F1 | راهنما: `help_topic` مدخل انتخاب‌شده |

یک کلیک چیزی را انتخاب می‌کند که دکمه روی آن رها شود؛ فشاری بیرون از همهٔ جعبه‌ها منوی بازشو را می‌بندد.

## همچنین ببینید

- [`PopupMenu` در مرجع کتابخانه](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md)، [ContextMenu](context-menu.md)، [MenuBar](menu-bar.md)
- [پنجره‌ها و منوها](../10-windows-and-menus.md)
