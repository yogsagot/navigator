<!-- source: 2dc25dfcc489 -->
# PopupMenu

Kisanduku cha menyu kinachofunguliwa peke yake, popote, kikijibu kwa kipengee kilichochaguliwa: `TMenuPopup` ya Turbo Vision, kile ambacho DOS Navigator ilikiendesha ili kutoa herufi za diski juu ya paneli. Huendeshwa kama kisanduku cha mazungumzo kinavyoendeshwa: `execute()` hurudisha `MenuItem` iliyochaguliwa, au None kwa Esc.

![Menyu ibukizi yenye kichwa "Go to" ikiwa na menyu ndogo yake ya Recent imefunguliwa kando yake](../../en/widgets/shots/popup-menu.svg)

Vipengee vyake havihitaji amri: menyu ibukizi hujibu kwa kipengee, na anayeiita hukifanyia kazi. Kipengee kinachotaja amri huwa kijivu wakati hakuna kitu kinachoweza kuiendesha.

## Katika markup

Vipengee ni `SubMenu`, inayotangazwa kama menyu yoyote; menyu ibukizi hutengenezwa na kuendeshwa kutoka Python:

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

## Katika Python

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

Iendeshe kutoka kwa kazi (task) ambayo kishughulikiaji huianzisha, kamwe isisubiriwe ndani ya kishughulikiaji, na usome jibu:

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

## Sifa

Zote ni za kiunda: `PopupMenu(menu, x, y, *, ...)`.

| Hoja | Chaguomsingi | Ni nini |
|---|---|---|
| `menu` | `SubMenu` tupu | Vipengee. |
| `x`, `y` | `0`, `0` | Kona ya juu kushoto ya kisanduku kwenye skrini; hurudishwa ndani ya skrini kisipotoshea. |
| `current` | `-1` | Kipengee kilichochaguliwa kinapofunguka; -1 kwa cha kwanza kinachoweza kuchaguliwa. |
| `title`, `footer` | `""` | Maelezo katika fremu ya juu na ya chini ya kisanduku. |
| `behind` | `None` | Wijeti ambayo mtazamo wake huamua ikiwa amri ya kipengee imewashwa. |
| `keys` | `()` | Vitufe vinavyofunga kisanduku kwenye kipengee kilichochaguliwa; `pressed` husema kipi, `selected` wapi. |
| `buttons` | `("left",)` | Vitufe vya kipanya vinavyochagua; menyu ya muktadha huongeza `"right"`. |
| `submenu` | `None` | `(index, current)`: menyu ndogo ya kisanduku cha kwanza ya kufunguliwa mara moja, na kipengee chake cha kuchagua. |
| `hints` | `()` | Kile upau wa vitufe husema wakati iko wazi, kama jozi za `(label, caption)`. |
| `help_topic` | `""` | Kile F1 huonyesha wakati kipengee kilichochaguliwa hakitaji mada. |

Baada ya kufungwa, `selected` ni faharasa ya kipengee kilichokuwa kimechaguliwa na `pressed` ni kitufe cha `keys` kilichoifunga, au None. Kisanduku kirefu kuliko skrini hukatwa kulingana nayo na husogezwa.

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| Up, Down, Home, End | Husogea, ikiruka mistari na kuzunguka |
| PgUp, PgDn | Urefu wa kisanduku, kinaposogezwa |
| Enter, herufi iliyowekwa alama | Huchagua; menyu ndogo hufunguka kando ya kipengee chake |
| Right, Left | Hufungua menyu ndogo iliyochaguliwa; hufunga kisanduku cha juu |
| Esc | Hufunga kisanduku cha juu; cha mwisho hujibu None |
| F1 | Usaidizi: `help_topic` ya kipengee kilichochaguliwa |

Kubofya huchagua kile kitufe kinachoachiliwa juu yake; kubonyeza nje ya kila kisanduku hufunga menyu ibukizi.

## Tazama pia

- [`PopupMenu` katika marejeo ya maktaba](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Madirisha na menyu](../10-windows-and-menus.md)
