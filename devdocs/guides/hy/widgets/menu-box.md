<!-- source: ca7062c22550 -->
# MenuBox

Մեկ բաց մենյու. գրառումների շրջանակված սյունակ, որոնցից մեկն ընտրված է, նկարված այնպես, ինչպես նկարում է Turbo Vision-ի `TMenuBox.Draw`-ը։ [MenuBar](menu-bar.md)-ը բացում է այն իր մակագրության տակ, իսկ [PopupMenu](popup-menu.md)-ն՝ ցանկացած տեղում. `MenuBox`-ն այն է, ինչ նրանք նկարում են, և իր սեփական ստեղներ չի ընդունում։

![«Edit» վերնագրով մենյուի տուփ, երկրորդ գրառումն ընտրված, իսկ մեկը՝ մոխրագույն](../../en/widgets/shots/menu-box.svg)

Հավելվածը հազվադեպ է ինքը տուփ ստեղծում. այն գրում է [SubMenu](menu-bar.md#submenu-menuitem-և-menuline)-ն և թողնում, որ գոտին կամ ելնող մենյուն բացի այն։ Ուղղակիորեն ստեղծեք այն՝ ստեղնաշարը չընդունող մենյու նկարելու համար, օրինակ՝ նախադիտում։

## Նշագրման մեջ

Թե ինչ է ցույց տալիս տուփը՝ `SubMenu`-ի գրառումներն են. տուփն ինքը ստեղծում է նա, ով բացում է այն.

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

## Python-ում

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

`MenuBox.measure(menu)`-ը այն `(width, height)`-ն է, որ զբաղեցնում է *menu*-ի տուփը. ամենալայն գրառումը գումարած վեց, նրա ստեղնը և երկու բացատ, երբեք տասից պակաս. մեկ շարք յուրաքանչյուր գրառման համար և երկուսը՝ շրջանակի։ Դրանից կարճ բացված տուփը ոլորվում է՝ `▲` և `▼` նշաններով իր շրջանակի վրա, որտեղ գրառումները թաքնված են։

## Հատկություններ

| Անուն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `menu` | `None` | Ցույց տրվող `SubMenu`-ն. կոնստրուկտորի առաջին արգումենտը։ |
| `current` | `-1` | Ընտրված գրառումը՝ ինդեքս `entries()`-ի մեջ. -1՝ ոչ մեկի համար։ |
| `title` | `""` | Վերին շրջանակի կենտրոնում դրված մակագրություն. տուփը լայնանում է այն տեղավորելու համար։ |
| `footer` | `""` | Ներքևի շրջանակի կենտրոնում դրված մակագրություն։ |
| `behind` | `None` | Վիջեթը, որի տեսանկյունից է որոշվում, թե որ գրառումներն են միացված։ |
| `shadow` | `True` | Այն գցում է Turbo Vision-ի ստվերը։ |

Գրառումը մոխրագույն է, երբ այն `disabled` է կամ `behind`-ից ոչինչ չի կարող գործարկել նրա հրամանը. միացված փոխանջատիչը նշվում է `√`-ով։ Նրա մասերը ոճերի աղյուսակի համար՝ `MenuBox::item` և `MenuBox::hotkey`, յուրաքանչյուրը `:selected`-ով և `:disabled`-ով։

## Ստեղներ

Ոչ մի. այն բացած գոտին կամ ելնող մենյուն է շարժում `current`-ը և ընտրում։ `step(delta)`-ն, `move(delta)`-ն և `page(delta)`-ն այն միջոցներն են, որոնցով նրանք շարժում են այն՝ բաց թողնելով բաժանիչները։

## Տե՛ս նաև

- [`MenuBox` գրադարանի տեղեկատուում](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Պատուհաններ և մենյուներ](../10-windows-and-menus.md)
