<!-- source: ca7062c22550 -->
# MenuBox

Egy nyitott menü: bejegyzések keretes oszlopa, amelyek közül egy ki van jelölve, úgy kirajzolva, ahogyan a Turbo
Vision `TMenuBox.Draw` rajzolja. Egy [MenuBar](menu-bar.md) a felirata alá gördít le egyet, egy
[PopupMenu](popup-menu.md) bárhol megnyit egyet; a `MenuBox` az, amit kirajzolnak, és saját billentyűt nem kezel.

![Egy „Edit” című menüdoboz, a második bejegyzés kijelölve, egy pedig szürke](../../en/widgets/shots/menu-box.svg)

Egy alkalmazás ritkán készít maga dobozt: megírja a [SubMenu](menu-bar.md#submenu-menuitem-és-menuline)-t, és
hagyja, hogy egy menüsor vagy egy felugró menü megnyissa. Akkor készítsen közvetlenül egyet, ha olyan menüt
akar kirajzolni, amely nem kapja meg a billentyűzetet, például egy előnézetet.

## A jelölőnyelvben

Amit egy doboz mutat, az egy `SubMenu` bejegyzései; magát a dobozt az készíti, aki megnyitja:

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

## Pythonban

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

A `MenuBox.measure(menu)` az a `(width, height)`, amelyet egy *menu* menühöz tartozó doboz elfoglal: a
legszélesebb bejegyzés plusz hat, a billentyűje és két szóköz, de sosem kevesebb tíznél; bejegyzésenként egy sor és
kettő a keretnek. Az ennél alacsonyabbra nyitott doboz görget, a keretén `▲` és `▼` jelzi, hol vannak rejtett
bejegyzések.

## Tulajdonságok

| Név | Alapérték | Mi ez |
|---|---|---|
| `menu` | `None` | A megjelenített `SubMenu`; a konstruktor első argumentuma. |
| `current` | `-1` | A kijelölt bejegyzés, egy index az `entries()` eredményébe; -1, ha nincs. |
| `title` | `""` | A felső keretben középre igazított felirat; a doboz kiszélesedik, hogy elférjen. |
| `footer` | `""` | Az alsó keretben középre igazított felirat. |
| `behind` | `None` | A widget, amelynek a szemszögéből eldől, mely bejegyzések engedélyezettek. |
| `shadow` | `True` | A Turbo Vision árnyékát veti. |

Egy bejegyzés szürke, ha `disabled`, vagy ha a `behind` felől semmi sem tudja futtatni a parancsát; egy bekapcsolt
kapcsoló `√` pipát kap. A részei egy stíluslap számára: `MenuBox::item` és `MenuBox::hotkey`, mindkettő
`:selected` és `:disabled` állapottal.

## Billentyűk

Nincsenek: a menüsor vagy a felugró menü, amely megnyitotta, mozgatja a `current` értéket és választ. A
`step(delta)`, a `move(delta)` és a `page(delta)` az, amivel mozgatják, az elválasztókat átugorva.

## Lásd még

- [`MenuBox` a könyvtári referenciában](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Ablakok és menük](../10-windows-and-menus.md)
