<!-- source: ca7062c22550 -->
# MenuBox

Menuyek vekirî: stûneke tomaran bi çarçove, yek ji wan hilbijartî, wekî ku `TMenuBox.Draw`-a Turbo Vision-ê xêz dike.
[MenuBar](menu-bar.md) yekê li bin sernavê xwe dadixe û [PopupMenu](popup-menu.md) yekê li her derê vedike; `MenuBox`
ew e ku ew xêz dikin, û ew bi xwe tu bişkojkan nagire.

![Qutiyeke menuyê bi sernavê "Edit", tomara duyem hilbijartî û yek gewr](../../en/widgets/shots/menu-box.svg)

Sepanek kêm caran qutiyekê bi xwe çêdike: ew [SubMenu](menu-bar.md#submenu-menuitem-û-menuline)-yê dinivîse û
dihêle ku rêzek an popupek wê veke. Yekê rasterast çêke da ku menuyeke ku klavyeyê nagire xêz bikî, wekî pêşdîtinekê.

## Di nîşankirinê de

Tiştê ku qutiyek nîşan dide tomarên `SubMenu`-yekê ne; qutî bi xwe ji aliyê wî ve tê çêkirin ku wê vedike:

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

## Di Python-ê de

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

`MenuBox.measure(menu)` ew `(width, height)` e ku qutiyek ji bo *menu* digire: tomara herî fireh plus şeş, bişkojka
wê û du valahî, qet ji dehan kêmtir nabe; ji bo her tomarê rêzek û du ji bo çarçoveyê. Qutiyek ku ji wê kurttir tê
vekirin digere, bi `▲` û `▼` li ser çarçoveya xwe li cihê ku tomar veşartî ne.

## Taybetmendî

| Nav | Pêşdanasîn | Çi ye |
|---|---|---|
| `menu` | `None` | `SubMenu`-ya ku tê nîşandan; argûmana yekem a constructor-ê. |
| `current` | `-1` | Tomara hilbijartî, îndeksek di `entries()` de; -1 ji bo tune. |
| `title` | `""` | Sernavek li navenda çarçoveya jorîn; qutî fireh dibe da ku wê bigire. |
| `footer` | `""` | Sernavek li navenda çarçoveya jêrîn. |
| `behind` | `None` | Widgeta ku ji nêrîna wê tê biryardan ka kîjan tomar çalak in. |
| `shadow` | `True` | Siya Turbo Vision-ê diavêje. |

Tomarek gewr e dema `disabled` be an ji `behind` tiştek nikare fermana wê bixebitîne; tomareke vekirin/girtinê (toggle) ku vekirî be bi
`√` tê nîşankirin. Beşên wê ji bo pelê şêwazan: `MenuBox::item` û `MenuBox::hotkey`, her yek bi `:selected` û
`:disabled`.

## Bişkojk

Tune: rêz an popupa ku ew vekiriye `current`-ê dibe û hildibijêre. `step(delta)`, `move(delta)` û `page(delta)` ew in
ku bi wan wê dibin, xetan derbas dikin.

## Binêre jî

- [`MenuBox` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Pace û menu](../10-windows-and-menus.md)
