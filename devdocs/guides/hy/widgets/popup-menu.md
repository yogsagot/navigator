<!-- source: 2dc25dfcc489 -->
# PopupMenu

Ինքնուրույն, ցանկացած տեղում բացված մենյուի տուփ, որը պատասխանում է ընտրված գրառումով. Turbo Vision-ի `TMenuPopup`-ը, որը DOS Navigator-ը գործարկում էր վահանակի վրա սկավառակների տառերն առաջարկելու համար։ Այն աշխատում է ինչպես երկխոսության պատուհանը. `execute()`-ը վերադարձնում է ընտրված `MenuItem`-ը, կամ None՝ Esc-ի դեպքում։

![«Go to» վերնագրով ելնող մենյու՝ իր Recent ենթամենյուն բացված կողքին](../../en/widgets/shots/popup-menu.svg)

Նրա գրառումներին հրաման պետք չէ. ելնող մենյուն պատասխանում է կետով, և կանչողն է գործում դրա հիման վրա։ Հրաման նշող կետը մոխրագույն է, քանի դեռ ոչինչ չի կարող գործարկել այն։

## Նշագրման մեջ

Գրառումները `SubMenu` են՝ հայտարարված ինչպես ցանկացած մենյու. ելնող մենյուն ստեղծվում և գործարկվում է Python-ից.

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

## Python-ում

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

Գործարկեք այն մշակիչի սկսած առաջադրանքից, երբեք մի սպասեք (await) մշակիչի ներսում, և կարդացեք պատասխանը.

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

## Հատկություններ

Բոլորը կոնստրուկտորինն են. `PopupMenu(menu, x, y, *, ...)`։

| Արգումենտ | Լռելյայն | Ինչ է այն |
|---|---|---|
| `menu` | դատարկ `SubMenu` | Գրառումները։ |
| `x`, `y` | `0`, `0` | Տուփի վերին ձախ անկյունը էկրանի վրա. հետ է տեղափոխվում էկրանի վրա, եթե չտեղավորվի։ |
| `current` | `-1` | Բացվելիս ընտրված գրառումը. -1՝ առաջինը, որը կարող է ընտրվել։ |
| `title`, `footer` | `""` | Մակագրություններ տուփի վերին և ներքևի շրջանակում։ |
| `behind` | `None` | Վիջեթը, որի տեսանկյունից է որոշվում, թե արդյոք գրառման հրամանը միացված է։ |
| `keys` | `()` | Ստեղներ, որոնք փակում են տուփը ընտրված գրառման վրա. `pressed`-ն ասում է՝ որը, `selected`-ը՝ որտեղ։ |
| `buttons` | `("left",)` | Մկնիկի կոճակները, որոնք ընտրում են. համատեքստային մենյուն ավելացնում է `"right"`։ |
| `submenu` | `None` | `(index, current)`. առաջին տուփի ենթամենյուն, որը պետք է միանգամից բացել, և դրա ընտրվելիք գրառումը։ |
| `hints` | `()` | Ինչ է ասում ստեղների գոտին, քանի դեռ այն բաց է՝ `(label, caption)` զույգերով։ |
| `help_topic` | `""` | Ինչ է ցույց տալիս F1-ը, երբ ընտրված գրառումը թեմա չի նշում։ |

Փակվելուց հետո `selected`-ը ընտրված եղած գրառման ինդեքսն է, իսկ `pressed`-ը՝ `keys`-ի այն ստեղնը, որը փակեց այն, կամ None։ Էկրանից բարձր տուփը կտրվում է ըստ էկրանի և ոլորվում է։

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Up, Down, Home, End | Շարժվել՝ բաց թողնելով բաժանիչները և պտտվելով շրջանաձև |
| PgUp, PgDn | Տուփի բարձրությամբ, երբ այն ոլորվում է |
| Enter, նշված տառը | Ընտրել. ենթամենյուն բացվում է իր գրառման կողքին |
| Right, Left | Բացել ընտրված ենթամենյուն. փակել վերին տուփը |
| Esc | Փակել վերին տուփը. վերջինը պատասխանում է None |
| F1 | Ուղեցույց. ընտրված գրառման `help_topic`-ը |

Սեղմումն ընտրում է այն, ինչի վրա կոճակը բաց է թողնվում. ցանկացած տուփից դուրս սեղմելը փակում է ելնող մենյուն։

## Տե՛ս նաև

- [`PopupMenu` գրադարանի տեղեկատուում](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Պատուհաններ և մենյուներ](../10-windows-and-menus.md)
