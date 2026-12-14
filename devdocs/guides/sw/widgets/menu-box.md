<!-- source: ca7062c22550 -->
# MenuBox

Menyu moja iliyo wazi: safu wima yenye fremu ya vipengee ambapo kimoja kimechaguliwa, ikichorwa kama `TMenuBox.Draw` ya Turbo Vision inavyoichora. [MenuBar](menu-bar.md) hukunjua moja chini ya maelezo yake na [PopupMenu](popup-menu.md) hufungua moja popote; `MenuBox` ndicho wanachochora, na haipokei vitufe vyake yenyewe.

![Kisanduku cha menyu chenye kichwa "Edit", kipengee cha pili kimechaguliwa na kimoja ni kijivu](../../en/widgets/shots/menu-box.svg)

Programu mara chache hutengeneza kisanduku yenyewe: huandika [SubMenu](menu-bar.md#submenu-menuitem-na-menuline) na kuacha upau au menyu ibukizi iifungue. Tengeneza kimoja moja kwa moja ili kuchora menyu isiyopokea kibodi, kama vile onyesho la kukagua.

## Katika markup

Kile kisanduku kinachoonyesha ni vipengee vya `SubMenu`; kisanduku chenyewe hutengenezwa na yeyote anayekifungua:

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

## Katika Python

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

`MenuBox.measure(menu)` ni `(width, height)` ambayo kisanduku cha *menu* huchukua: kipengee kipana zaidi jumlisha sita, kitufe chake na nafasi mbili, kamwe si chini ya kumi; safu moja kwa kila kipengee na mbili kwa fremu. Kisanduku kilichofunguliwa kifupi kuliko hivyo husogezwa, na `▲` na `▼` kwenye fremu yake mahali vipengee vimefichwa.

## Sifa

| Jina | Chaguomsingi | Ni nini |
|---|---|---|
| `menu` | `None` | `SubMenu` inayoonyeshwa; hoja ya kwanza ya kiunda. |
| `current` | `-1` | Kipengee kilichochaguliwa, faharasa katika `entries()`; -1 kwa hakuna. |
| `title` | `""` | Maelezo yaliyo katikati ya fremu ya juu; kisanduku hupanuka ili kuyashikilia. |
| `footer` | `""` | Maelezo yaliyo katikati ya fremu ya chini. |
| `behind` | `None` | Wijeti ambayo mtazamo wake huamua vipengee vipi vimewashwa. |
| `shadow` | `True` | Hutoa kivuli cha Turbo Vision. |

Kipengee huwa kijivu kikiwa `disabled` au hakuna kitu kinachoweza kuendesha amri yake kutoka `behind`; swichi iliyowashwa hutiwa alama `√`. Sehemu zake kwa laha ya mitindo: `MenuBox::item` na `MenuBox::hotkey`, kila moja ikiwa na `:selected` na `:disabled`.

## Vitufe

Hakuna: upau au menyu ibukizi iliyokifungua ndiyo husogeza `current` na kuchagua. `step(delta)`, `move(delta)` na `page(delta)` ndivyo wanavyokisogeza, wakiruka mistari.

## Tazama pia

- [`MenuBox` katika marejeo ya maktaba](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Madirisha na menyu](../10-windows-and-menus.md)
